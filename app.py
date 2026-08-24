import os
import sys
import json
import uuid
import socket
import numpy as np
from PIL import Image
from dotenv import load_dotenv

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

from flask import Flask, render_template, request, jsonify, redirect, send_from_directory, url_for

# Load environment variables from .env if present
load_dotenv()

# Import structured knowledge base & chatbot engine
from disease_knowledge import get_disease_info, DISEASE_KNOWLEDGE_BASE
from chatbot_engine import process_chat_message, diagnose_leaf_with_gemini_vision

# Suppress noisy TensorFlow logs
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '2'

import tensorflow as tf

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 15 * 1024 * 1024  # 15 MB upload limit
UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'uploadimages')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# 39 original labels matching the pre-trained model outputs
LABELS = [
    'Apple___Apple_scab',
    'Apple___Black_rot',
    'Apple___Cedar_apple_rust',
    'Apple___healthy',
    'Background_without_leaves',
    'Blueberry___healthy',
    'Cherry___Powdery_mildew',
    'Cherry___healthy',
    'Corn___Cercospora_leaf_spot Gray_leaf_spot',
    'Corn___Common_rust',
    'Corn___Northern_Leaf_Blight',
    'Corn___healthy',
    'Grape___Black_rot',
    'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)',
    'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)',
    'Peach___Bacterial_spot',
    'Peach___healthy',
    'Pepper,_bell___Bacterial_spot',
    'Pepper,_bell___healthy',
    'Potato___Early_blight',
    'Potato___Late_blight',
    'Potato___healthy',
    'Raspberry___healthy',
    'Soybean___healthy',
    'Squash___Powdery_mildew',
    'Strawberry___Leaf_scorch',
    'Strawberry___healthy',
    'Tomato___Bacterial_spot',
    'Tomato___Early_blight',
    'Tomato___Late_blight',
    'Tomato___Leaf_Mold',
    'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites Two-spotted_spider_mite',
    'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus',
    'Tomato___Tomato_mosaic_virus',
    'Tomato___healthy'
]

# Legacy JSON mapping preservation
try:
    with open("plant_disease.json", 'r') as file:
        plant_disease_legacy = json.load(file)
except Exception:
    plant_disease_legacy = []

# Load model ONCE at startup (Singleton Pattern)
MODEL_PATH = "models/Plant_disease_pwp.keras"
print(f"[Plant Doctor AI] Loading neural network model from {MODEL_PATH}...")
try:
    model = tf.keras.models.load_model(MODEL_PATH)
    # Warm up model with dummy forward pass for instant subsequent predictions
    dummy_input = np.zeros((1, 160, 160, 3), dtype=np.float32)
    _ = model.predict(dummy_input, verbose=0)
    print("[Plant Doctor AI] Model loaded & warmed up successfully. Ready for inference!")
except Exception as e:
    print(f"[Plant Doctor AI] ERROR loading model: {e}")
    model = None

import time

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'webp'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def cleanup_old_uploads(folder, max_age_seconds=7200, max_files=100):
    """
    Safely removes temporary uploaded leaf images older than retention period
    or trims folder when file count exceeds max_files limit.
    """
    try:
        if not os.path.exists(folder):
            return
        now = time.time()
        files = []
        for filename in os.listdir(folder):
            filepath = os.path.join(folder, filename)
            if os.path.isfile(filepath) and not filename.startswith('.'):
                try:
                    mtime = os.path.getmtime(filepath)
                    if now - mtime > max_age_seconds:
                        os.remove(filepath)
                    else:
                        files.append((mtime, filepath))
                except Exception:
                    pass
        if len(files) > max_files:
            files.sort(key=lambda x: x[0])
            for _, path in files[:len(files) - max_files]:
                try:
                    os.remove(path)
                except Exception:
                    pass
    except Exception as e:
        print(f"[Plant Doctor AI] Storage cleanup note: {e}")

def check_image_quality(image_path):
    """
    Performs lightweight image quality inspection for darkness, overexposure, and low resolution.
    Returns a list of human-friendly advisory notices if lighting/quality is sub-optimal.
    """
    warnings = []
    try:
        with Image.open(image_path) as img:
            width, height = img.size
            if width < 80 or height < 80:
                warnings.append("Low resolution image. For best diagnosis, upload a higher resolution photo.")
            
            gray = img.convert('L')
            stat = np.array(gray)
            mean_lum = float(np.mean(stat))
            std_lum = float(np.std(stat))
            
            if mean_lum < 30:
                warnings.append("Image is very dark. Ensure good lighting on the leaf.")
            elif mean_lum > 245:
                warnings.append("Image is overexposed. Avoid direct bright glare.")
            elif std_lum < 15:
                warnings.append("Low contrast/possible blur detected. Ensure leaf veins and lesions are in sharp focus.")
    except Exception:
        pass
    return warnings

def get_confidence_category(conf_val):
    """
    Maps numerical confidence values into standardized diagnostic tiers.
    90–100% → High Confidence
    70–89%  → Good Confidence
    50–69%  → Moderate Confidence
    Below 50% → Low Confidence
    """
    try:
        val = float(conf_val)
    except Exception:
        val = 50.0
        
    if val >= 90.0:
        return "High Confidence", None
    elif val >= 70.0:
        return "Good Confidence", None
    elif val >= 50.0:
        return "Moderate Confidence", None
    else:
        return "Low Confidence", "Low confidence result. Please upload a clearer image of a single leaf in good lighting."

def extract_features(image_path):
    """
    Loads and preprocesses image for the (160, 160, 3) model input.
    Preserves exact preprocessing logic.
    """
    image = tf.keras.utils.load_img(image_path, target_size=(160, 160))
    feature = tf.keras.utils.img_to_array(image)
    feature = np.array([feature], dtype=np.float32)
    return feature

def sanitize_gemini_response(data, engine_name="Gemini AI"):
    """
    Ensures all keys expected by the frontend JavaScript are converted to arrays.
    Prevents JS 'items.forEach is not a function' errors.
    """
    if not isinstance(data, dict):
        return None

    def ensure_list(val):
        if isinstance(val, list):
            return [str(x) for x in val]
        elif isinstance(val, str):
            lines = [line.strip("- *1234567890. ") for line in val.split("\n") if line.strip()]
            return lines if lines else [val]
        elif val is None:
            return []
        return [str(val)]

    # Standardize list fields
    symptoms = ensure_list(data.get('symptoms', []))
    causes = ensure_list(data.get('causes', []))
    org_treat = ensure_list(data.get('organic_treatment', data.get('treatment_organic', [])))
    chem_treat = ensure_list(data.get('chemical_treatment', data.get('treatment_chemical', [])))
    prevention = ensure_list(data.get('prevention', []))
    top_candidates = data.get('top_candidates', [])
    if not isinstance(top_candidates, list):
        top_candidates = []

    conf_score = float(data.get('confidence', 92.0))
    conf_score = max(0.0, min(100.0, conf_score))
    conf_category, conf_warning = get_confidence_category(conf_score)

    raw_name = str(data.get('raw_name') or data.get('display_name', '')).replace(" — ", "___").replace(" - ", "___").replace(" ", "_")
    clean_data = {
        "display_name": str(data.get('display_name', 'Plant Diagnosis')),
        "plant_name": str(data.get('plant_name', data.get('plant', 'Plant'))),
        "plant": str(data.get('plant', data.get('plant_name', 'Plant'))),
        "condition_name": str(data.get('condition_name', data.get('condition', 'Condition'))),
        "condition": str(data.get('condition', data.get('condition_name', 'Condition'))),
        "status": str(data.get('status', 'Diseased')),
        "confidence": conf_score,
        "confidence_category": conf_category,
        "confidence_warning": conf_warning,
        "description": str(data.get('description', '')),
        "symptoms": symptoms,
        "causes": causes,
        "treatment": org_treat if org_treat else chem_treat,
        "organic_treatment": org_treat,
        "treatment_organic": org_treat,
        "chemical_treatment": chem_treat,
        "treatment_chemical": chem_treat,
        "prevention": prevention,
        "top_candidates": top_candidates,
        "ai_engine": engine_name,
        "raw_name": raw_name,
        "disease_key": raw_name
    }

    return clean_data

def diagnose_leaf_with_gemini_3_5_flash_lite(image_path):
    """
    Primary Cloud Vision Engine: Uses Gemini 3.5 Flash Lite to diagnose any leaf image.
    """
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("[Plant Doctor AI] ❌ GEMINI_API_KEY not found in .env.")
        return None

    prompt = (
        "You are an expert plant pathologist. Analyze this leaf image and respond strictly in JSON format with these exact keys:\n"
        "{\n"
        '  "display_name": "Plant - Condition Name",\n'
        '  "plant_name": "Species Name",\n'
        '  "condition_name": "Disease or Healthy",\n'
        '  "status": "Diseased or Healthy",\n'
        '  "confidence": 92,\n'
        '  "description": "Short overview",\n'
        '  "symptoms": ["Symptom 1", "Symptom 2"],\n'
        '  "causes": ["Cause 1", "Cause 2"],\n'
        '  "organic_treatment": ["Remedy 1", "Remedy 2"],\n'
        '  "chemical_treatment": ["Control 1", "Control 2"],\n'
        '  "prevention": ["Prevention 1", "Prevention 2"]\n'
        "}\n"
        "Return ONLY raw valid JSON, without any extra text or markdown wrap."
    )

    try:
        # Try Google GenAI SDK
        try:
            from google import genai
            from google.genai import types
            
            client = genai.Client(api_key=api_key)
            img = Image.open(image_path)
            
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=[prompt, img],
                config=types.GenerateContentConfig(response_mime_type="application/json")
            )
            raw_text = response.text.strip()
            parsed_json = json.loads(raw_text)
            return sanitize_gemini_response(parsed_json, engine_name="Gemini AI")

        except ImportError:
            # Fallback to google-generativeai SDK
            import google.generativeai as genai_legacy
            genai_legacy.configure(api_key=api_key)
            model_g = genai_legacy.GenerativeModel("gemini-3.5-flash-lite")
            img = Image.open(image_path)
            
            response = model_g.generate_content([prompt, img])
            raw_text = response.text.strip()
            if raw_text.startswith("```json"):
                raw_text = raw_text[7:]
            if raw_text.startswith("```"):
                raw_text = raw_text[3:]
            if raw_text.endswith("```"):
                raw_text = raw_text[:-3]
            
            parsed_json = json.loads(raw_text.strip())
            return sanitize_gemini_response(parsed_json, engine_name="Gemini AI")

    except Exception as e:
        print(f"[Plant Doctor AI] ❌ Gemini primary error: {type(e).__name__} - {e}")
        return None

def run_model_prediction(image_path):
    """
    Primary Diagnostic Engine:
    1. Runs Gemini 3.5 Flash Lite Cloud Vision.
    2. Runs Secondary Gemini Vision fallback from chatbot_engine.
    3. Gracefully falls back to local Keras CNN model if offline.
    """
    # Clean up old upload artifacts periodically
    cleanup_old_uploads(UPLOAD_FOLDER)
    quality_warnings = check_image_quality(image_path)

    # 1. PRIMARY: Cloud Vision (Gemini 3.5 Flash Lite)
    print("\n🤖 TRYING GEMINI PRIMARY...")
    gemini_result = diagnose_leaf_with_gemini_3_5_flash_lite(image_path)
    if gemini_result and gemini_result.get("display_name"):
        print("✅ GEMINI PRIMARY SUCCESS")
        print("🌿 Prediction:", gemini_result.get("display_name"))
        print("📊 Confidence:", gemini_result.get("confidence"))
        gemini_result["quality_warnings"] = quality_warnings
        return gemini_result
    
    print("❌ GEMINI PRIMARY FAILED")

    # 2. SECONDARY CLOUD ATTEMPT: Existing chatbot engine vision fallback
    print("\n🤖 TRYING SECONDARY GEMINI...")
    try:
        gemini_fallback = diagnose_leaf_with_gemini_vision(image_path)
        if gemini_fallback and gemini_fallback.get("display_name"):
            print("✅ SECONDARY GEMINI SUCCESS")
            print("🌿 Prediction:", gemini_fallback.get("display_name"))
            sanitized = sanitize_gemini_response(gemini_fallback, engine_name="Gemini Vision Fallback")
            sanitized["quality_warnings"] = quality_warnings
            return sanitized
    except Exception as gemini_err:
        print(f"[Plant Doctor AI] Chatbot engine vision fallback error: {gemini_err}")

    # 3. LOCAL FALLBACK: Offline TensorFlow Keras Model
    print("\n🧠 USING LOCAL CNN MODEL")
    print("❌ BOTH GEMINI ATTEMPTS FAILED")
    if model is None:
        raise RuntimeError("ML model is not loaded.")
    
    features = extract_features(image_path)
    raw_sigmoid = model.predict(features, verbose=0)[0]
    
    # Invert sigmoid to recover logits: z = log(p / (1 - p)) and compute true softmax probability distribution
    eps = 1e-7
    p_clipped = np.clip(raw_sigmoid, eps, 1.0 - eps)
    logits = np.log(p_clipped / (1.0 - p_clipped))
    exp_logits = np.exp(logits - np.max(logits))
    raw_predictions = exp_logits / np.sum(exp_logits)
    
    predicted_idx = int(np.argmax(raw_predictions))
    predicted_label = LABELS[predicted_idx]
    confidence_score = round(float(raw_predictions[predicted_idx]) * 100, 1)

    print("📌 Predicted Index:", predicted_idx)
    print("🌿 CNN Prediction:", predicted_label)
    print("📊 CNN Confidence:", confidence_score, "%")

    top_indices = np.argsort(raw_predictions)[::-1][:3]
    print("\n🏆 TOP 3 CNN PREDICTIONS:")
    for idx in top_indices:
        confidence = float(raw_predictions[idx]) * 100
        print(f"{LABELS[idx]} → {confidence:.2f}%")
    
    top_candidates = []
    for idx in top_indices:
        top_candidates.append({
            "label": LABELS[idx],
            "display_name": get_disease_info(LABELS[idx]).get("display_name"),
            "confidence": round(float(raw_predictions[idx]) * 100, 1)
        })
    
    conf_category, conf_warning = get_confidence_category(confidence_score)
    disease_info = get_disease_info(predicted_label)
    disease_info["confidence"] = confidence_score
    disease_info["confidence_category"] = conf_category
    disease_info["confidence_warning"] = conf_warning
    disease_info["top_candidates"] = top_candidates
    disease_info["ai_engine"] = "Local CNN Fallback"
    disease_info["raw_name"] = predicted_label
    disease_info["disease_key"] = predicted_label
    disease_info["quality_warnings"] = quality_warnings
    
    if predicted_idx < len(plant_disease_legacy):
        disease_info["legacy_cause"] = plant_disease_legacy[predicted_idx].get("cause", "")
        disease_info["legacy_cure"] = plant_disease_legacy[predicted_idx].get("cure", "")
    
    return disease_info

@app.route('/uploadimages/<path:filename>')
def uploaded_images(filename):
    return send_from_directory(UPLOAD_FOLDER, filename)

@app.route('/', methods=['GET'])
def home():
    return render_template('home.html', result=False)

@app.route('/upload/', methods=['POST', 'GET'])
def uploadimage():
    if request.method == 'GET':
        return redirect(url_for('home'))
    
    if 'img' not in request.files:
        if request.headers.get('Accept') == 'application/json' or request.is_json:
            return jsonify({"success": False, "error": "No image file provided in request."}), 400
        return render_template('home.html', result=False, error="Please select an image to analyze.")
    
    file = request.files['img']
    if file.filename == '' or not allowed_file(file.filename):
        if request.headers.get('Accept') == 'application/json' or request.is_json:
            return jsonify({"success": False, "error": "Invalid file format. Please upload JPG, PNG, or WEBP."}), 400
        return render_template('home.html', result=False, error="Unsupported file format. Please upload a valid image.")
    
    try:
        ext = file.filename.rsplit('.', 1)[1].lower()
        secure_name = f"leaf_{uuid.uuid4().hex[:12]}.{ext}"
        saved_path = os.path.join(UPLOAD_FOLDER, secure_name)
        file.save(saved_path)
        
        with Image.open(saved_path) as img:
            img.verify()
        
        prediction_result = run_model_prediction(saved_path)
        image_web_path = f"/uploadimages/{secure_name}"
        
        if request.headers.get('Accept') == 'application/json' or request.args.get('format') == 'json':
            return jsonify({
                "success": True,
                "imagepath": image_web_path,
                "prediction": prediction_result
            })
        
        return render_template(
            'home.html',
            result=True,
            imagepath=image_web_path,
            prediction=prediction_result
        )
    except Exception as e:
        print(f"[Plant Doctor AI] Prediction error: {e}")
        if request.headers.get('Accept') == 'application/json' or request.is_json:
            return jsonify({"success": False, "error": "AI could not process this image. Please try another photo."}), 500
        return render_template('home.html', result=False, error="Could not process image. Please try a clearer leaf photo.")

@app.route('/api/predict', methods=['POST'])
def api_predict():
    if 'img' not in request.files:
        return jsonify({"success": False, "error": "No image file uploaded."}), 400
    
    file = request.files['img']
    if file.filename == '' or not allowed_file(file.filename):
        return jsonify({"success": False, "error": "Invalid file format. Allowed: JPG, JPEG, PNG, WEBP."}), 400
    
    try:
        ext = file.filename.rsplit('.', 1)[1].lower()
        secure_name = f"leaf_{uuid.uuid4().hex[:12]}.{ext}"
        saved_path = os.path.join(UPLOAD_FOLDER, secure_name)
        file.save(saved_path)
        
        with Image.open(saved_path) as img:
            img.verify()
            
        prediction_result = run_model_prediction(saved_path)
        image_web_path = f"/uploadimages/{secure_name}"
        
        return jsonify({
            "success": True,
            "imagepath": image_web_path,
            "prediction": prediction_result
        })
    except Exception as e:
        print(f"[Plant Doctor AI] API error: {e}")
        return jsonify({"success": False, "error": "Failed to analyze leaf image. Please ensure the photo is clear and valid."}), 500

@app.route('/chat', methods=['POST'])
def chat():
    data = request.get_json(force=True, silent=True) or {}
    message = data.get('message', '').strip()
    disease_key = data.get('disease') or data.get('disease_key') or data.get('raw_name') or 'General___Plant_Care'
    history = data.get('history', [])
    
    if not message:
        return jsonify({"success": False, "error": "Message is required."}), 400
    
    chat_result = process_chat_message(message, disease_key, history)
    return jsonify(chat_result)

@app.route('/api/vision-inspect', methods=['POST'])
def api_vision_inspect():
    data = request.get_json(force=True, silent=True) or {}
    image_rel_path = data.get('imagepath', '').strip()
    
    if not image_rel_path:
        return jsonify({"success": False, "error": "Image path is required."}), 400
    
    filename = os.path.basename(image_rel_path)
    full_path = os.path.join(UPLOAD_FOLDER, filename)
    
    if not os.path.exists(full_path):
        full_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), image_rel_path.lstrip('/'))
    
    if not os.path.exists(full_path):
        return jsonify({"success": False, "error": "Image file not found on server."}), 404
    
    vision_result = diagnose_leaf_with_gemini_3_5_flash_lite(full_path) or diagnose_leaf_with_gemini_vision(full_path)
    if vision_result:
        return jsonify({"success": True, "report": vision_result.get("description"), "diagnosis": vision_result})
    return jsonify({"success": False, "error": "Vision inspection failed."}), 500

@app.route('/api/info', methods=['GET'])
def api_info():
    return jsonify({
        "status": "online",
        "app_name": "Plant Doctor AI",
        "version": "2.0",
        "classes_supported": len(LABELS),
        "model_loaded": model is not None,
        "ai_engine": "Gemini 3.5 Flash Lite Cloud Vision" if os.environ.get("GEMINI_API_KEY") else "Offline Knowledge Engine"
    })

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(('8.8.8.8', 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "127.0.0.1"

if __name__ == "__main__":
    local_ip = get_local_ip()
    port = 5000
    print("\n" + "=" * 65)
    print("🌿 PLANT DOCTOR AI - SERVER INITIALIZED")
    print("=" * 65)
    print(f"• Local Desktop Access:  http://localhost:{port}")
    print(f"• Mobile Wi-Fi Access:   http://{local_ip}:{port}")
    print("• Binding to all interfaces: 0.0.0.0")
    print("=" * 65 + "\n")
    app.run(host="0.0.0.0", port=port, debug=True)