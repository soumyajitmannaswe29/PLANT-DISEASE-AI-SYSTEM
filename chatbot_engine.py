"""
Plant Doctor AI - Intelligent Chatbot & Vision Engine
Provides context-aware conversational assistance using Gemini 3.1 Flash Lite (Chat API)
and multimodal vision inspection using Gemini 3.5 Flash Lite.
"""

import os
import sys
import json
import re
from PIL import Image

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding='utf-8', errors='replace')
        sys.stderr.reconfigure(encoding='utf-8', errors='replace')
    except Exception:
        pass

from disease_knowledge import get_disease_info

try:
    from google import genai
    from google.genai import types
    HAS_GOOGLE_GENAI = True
except ImportError:
    HAS_GOOGLE_GENAI = False

# Model Routing Configuration
CHAT_MODELS_FALLBACK = ["gemini-3.1-flash-lite", "gemini-3.5-flash-lite", "gemini-3.6-flash"]
VISION_MODELS_FALLBACK = ["gemini-3.5-flash-lite", "gemini-3.6-flash", "gemini-3.1-flash-lite"]

DISCLAIMER_TEXT = "🌿 **Disclaimer:** *Plant Doctor AI provides general agricultural guidance. Always follow chemical label safety instructions and consult a certified agronomy specialist for severe crop issues.*"


def _resolve_disease_context(disease_key: str) -> dict:
    """
    Guarantees strict active plant diagnosis context and completely purges 
    unintended default fallbacks.
    """
    # Clean and reject invalid keys
    clean_key = str(disease_key or "").strip()
    if not clean_key or clean_key.lower() in ["none", "undefined", "null"]:
        clean_key = "General___Plant_Care"

    # 1. Direct lookup from knowledge base (now with case-insensitive and dash normalization)
    info = get_disease_info(clean_key)
    if info and info.get("display_name") and "Consult an agricultural specialist" not in info.get("description", ""):
        return info

    # 3. Dynamic parsing from string if knowledge base returned default
    parts = re.split(r'___|—|-', clean_key)
    raw_plant = parts[0].strip().replace("_", " ") if len(parts) > 0 and parts[0] else "Plant"
    raw_condition = parts[1].strip().replace("_", " ") if len(parts) > 1 and parts[1] else "Condition"

    if raw_plant.lower() in ["none", "undefined", "null", "general"]:
        raw_plant = "Plant"

    # Force dynamic dict if knowledge base returned an unrelated plant
    if info and info.get("plant", "").lower() not in clean_key.lower() and "tomato" not in clean_key.lower():
        is_healthy = "healthy" in raw_condition.lower()
        return {
            "plant": raw_plant,
            "display_name": f"{raw_plant} — {raw_condition}",
            "botanical_name": "",
            "condition": raw_condition,
            "status": "healthy" if is_healthy else "diseased",
            "category": "Healthy Plant" if is_healthy else "Fungal Infection",
            "severity": "None" if is_healthy else "Moderate",
            "symptoms": [f"Visual lesions, blotches, or foliage damage characteristic of {raw_condition} on {raw_plant}."],
            "causes": [f"Pathogenic or environmental drivers causing {raw_condition} on {raw_plant}."],
            "treatment": [
                f"Prune and safely dispose of infected {raw_plant} foliage.",
                f"Apply target fungicides or organic controls specified for {raw_condition}.",
                "Switch to drip irrigation and increase air movement between plants."
            ],
            "prevention": [f"Rotate crops and use disease-resistant varieties of {raw_plant}."],
            "quick_questions": [
                f"How do I treat {raw_condition} on my {raw_plant}?",
                f"What fungicides work best for {raw_condition}?",
                f"How can I prevent {raw_condition} from spreading?"
            ],
            "diagnostic_reasoning": f"Active context locked strictly to {raw_plant} diagnosed with {raw_condition}."
        }

    return info or {
        "plant": raw_plant,
        "display_name": f"{raw_plant} — {raw_condition}",
        "condition": raw_condition,
        "status": "diseased",
        "category": "Agricultural Pathology",
        "severity": "Moderate",
        "symptoms": [f"Symptoms of {raw_condition}"],
        "causes": ["Biological pathogen or crop stress"],
        "treatment": [f"Apply standard treatments for {raw_condition} on {raw_plant}."],
        "prevention": ["Maintain clean cultivation practices."],
        "quick_questions": [f"How do I manage {raw_condition}?"]
    }


def diagnose_leaf_with_gemini_vision(image_path: str) -> dict:
    """
    High-Precision AI Vision Engine using Gemini 3.5 Flash Lite.
    """
    api_key = (
        os.environ.get("GEMINI_API_KEY") or
        os.environ.get("AI_API_KEY") or
        os.environ.get("GOOGLE_API_KEY")
    )
    
    if not api_key or not HAS_GOOGLE_GENAI:
        return None
    
    prompt = """You are a Senior Plant Pathologist and Certified Botanical Diagnostician.

Conduct a rigorous step-by-step diagnostic examination of this plant image:

STEP 1: BOTANICAL MORPHOLOGY & SPECIES IDENTIFICATION
- Identify leaf structure and species (Apple, Barley, Tomato, Wheat, Mango, Rice, etc.).

STEP 2: MICROSCOPIC & MACROSCOPIC PATHOLOGY INSPECTION
- Inspect leaf for fungal mycelium, blotches, lesions, rust pustules, chlorosis, necrosis.
- If no disease symptoms are present, explicitly classify as Healthy.

STEP 3: STRUCTURED OUTPUT
Format strictly as a valid JSON object matching this schema:
{
  "display_name": "Plant Common Name — Condition Name",
  "plant": "Plant Common Name",
  "botanical_name": "Scientific Name",
  "condition": "Condition / Disease Name",
  "status": "diseased" or "healthy" or "invalid",
  "category": "Fungal Infection" or "Bacterial Infection" or "Viral Infection" or "Pest Damage" or "Nutrient Deficiency" or "Healthy Plant",
  "severity": "None" or "Low" or "Moderate" or "High" or "Critical",
  "confidence": 98.5,
  "diagnostic_reasoning": "Scientific visual explanation confirming diagnosis.",
  "description": "Visual diagnostic description of condition.",
  "symptoms": ["Symptom 1", "Symptom 2"],
  "causes": ["Cause 1", "Cause 2"],
  "treatment": ["Immediate Action", "Organic Solution", "Chemical Control"],
  "prevention": ["Prevention tip 1", "Prevention tip 2"],
  "professional_advice": "Extension guidance.",
  "quick_questions": ["Question 1?", "Question 2?"]
}
Return only JSON."""

    try:
        client = genai.Client(api_key=api_key)
        img = Image.open(image_path)
        
        for model_name in VISION_MODELS_FALLBACK:
            try:
                res = client.models.generate_content(
                    model=model_name,
                    contents=[img, prompt],
                    config=types.GenerateContentConfig(
                        response_mime_type="application/json",
                        temperature=0.1
                    )
                )
                clean_text = res.text.strip()
                data = json.loads(clean_text)
                data["ai_engine"] = f"Gemini Vision ({model_name})"
                data["raw_name"] = f"{data.get('plant', 'Plant')}___{data.get('condition', 'Condition').replace(' ', '_')}"
                return data
            except Exception as model_err:
                print(f"[Plant Doctor AI Vision] Model {model_name} error: {model_err}")
                continue
                
    except Exception as e:
        print(f"[Plant Doctor AI Vision] Gemini Vision diagnosis failed: {e}")
    
    return None


def _call_gemini_chat_api(api_key: str, message: str, disease_info: dict, history: list) -> str:
    """
    Calls Google Gemini Chat API using client.chats.create with Gemini 3.1 Flash Lite.
    """
    try:
        client = genai.Client(api_key=api_key)
        
        symptoms_str = "; ".join(disease_info.get("symptoms", [])) if isinstance(disease_info.get("symptoms"), list) else str(disease_info.get("symptoms", ""))
        causes_str = "; ".join(disease_info.get("causes", [])) if isinstance(disease_info.get("causes"), list) else str(disease_info.get("causes", ""))
        
        treatment_raw = disease_info.get("treatment", disease_info.get("organic_treatment", []))
        treatment_str = "; ".join(treatment_raw) if isinstance(treatment_raw, list) else str(treatment_raw)
        
        prevention_raw = disease_info.get("prevention", [])
        prevention_str = "; ".join(prevention_raw) if isinstance(prevention_raw, list) else str(prevention_raw)
        
        reasoning_str = disease_info.get("diagnostic_reasoning", disease_info.get("description", ""))
        plant_name = disease_info.get('plant', 'Plant')
        display_name = disease_info.get('display_name', 'Plant Condition')

        system_instruction = f"""You are 🌿 Plant Doctor AI, an authoritative agricultural plant pathologist and certified crop advisor.

CRITICAL DIAGNOSTIC LOCK:
- Active Plant: {plant_name} ({disease_info.get('botanical_name', '')})
- Active Condition: {display_name}
- Category: {disease_info.get('category', 'Condition')}
- Severity: {disease_info.get('severity', 'Moderate')}
- Diagnostic Context: {reasoning_str}
- Symptoms: {symptoms_str}
- Known Causes: {causes_str}
- Recommended Treatments: {treatment_str}
- Prevention Protocols: {prevention_str}

STRICT CONVERSATIONAL GUIDELINES:
1. Focus strictly on {plant_name} and {display_name}.
2. Handle conversational follow-up questions seamlessly:
   - "What should I do?" → Provide a prioritized 1-2-3 immediate action plan.
   - "How can I treat it?" → Contrast organic remedies with chemical fungicides/bactericides.
   - "Is it dangerous / Will it spread?" → Explain transmission risks to adjacent crops and isolation steps.
   - "How can I prevent it?" → Give actionable cultural, irrigation, and sanitation rules.
3. Be concise, structured (use bullet points), authoritative, and practical for home gardeners and farmers alike."""

        formatted_history = []
        if history:
            # Filter and sanitize history so it starts with a user turn
            valid_turns = [item for item in history if item.get("text")]
            while valid_turns and valid_turns[0].get("sender") == "bot":
                valid_turns.pop(0)

            for item in valid_turns[-6:]:
                role = "user" if item.get("sender") == "user" else "model"
                formatted_history.append(types.Content(
                    role=role,
                    parts=[types.Part.from_text(text=item.get("text", ""))]
                ))

        user_prompt_with_context = f"[Active Context: {display_name}]\n{message}"

        for model_name in CHAT_MODELS_FALLBACK:
            try:
                chat_session = client.chats.create(
                    model=model_name,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        temperature=0.2,
                        max_output_tokens=700
                    ),
                    history=formatted_history
                )
                response = chat_session.send_message(user_prompt_with_context)
                return response.text.strip()
            except Exception as e:
                print(f"[Plant Doctor AI Chat] {model_name} error: {e}")
                continue
                
    except Exception as e:
        print(f"[Plant Doctor AI] Chat creation error: {e}")
    
    return None


def _generate_offline_response(message: str, disease_info: dict) -> str:
    """Intelligent fallback response generator for offline execution with intent routing."""
    msg = message.lower().strip()
    plant = disease_info.get("plant", "Plant")
    display_name = disease_info.get("display_name", "Plant Condition")
    is_healthy = disease_info.get("status") == "healthy" or "healthy" in display_name.lower()
    
    if is_healthy:
        return (
            f"### 🌿 Health & Maintenance for {plant}\n\n"
            f"Your **{plant}** foliage is currently in **healthy condition** with no active fungal or bacterial infection detected.\n\n"
            f"**Recommended Maintenance:**\n"
            f"- **Irrigation:** Water deeply at the soil base rather than overhead wetting.\n"
            f"- **Sunlight & Air:** Ensure adequate sunlight and good airflow through the canopy.\n"
            f"- **Nutrition:** Apply balanced organic compost or slow-release fertilizer.\n\n"
            f"{DISCLAIMER_TEXT}"
        )
    
    # 1. Prevention / Protection intent
    if any(w in msg for w in ["prevent", "protect", "avoid", "stop from spreading", "future"]):
        prev_data = disease_info.get("prevention", [])
        prev_list = "\n".join([f"- {p}" for p in prev_data]) if isinstance(prev_data, list) else f"- {prev_data}"
        return (
            f"### 🛡️ Prevention Protocols for {display_name}\n\n"
            f"To protect your **{plant}** and prevent future occurrences of **{display_name}**:\n\n"
            f"{prev_list}\n\n"
            f"**Cultural Best Practices:**\n"
            f"1. Practice 2–3 year crop rotation where applicable.\n"
            f"2. Sanitize pruning shears between cuts with 70% isopropyl alcohol.\n"
            f"3. Space plants properly to ensure maximum air circulation.\n\n"
            f"{DISCLAIMER_TEXT}"
        )

    # 2. Causes / Pathogens intent
    if any(w in msg for w in ["cause", "why", "pathogen", "source", "origin", "reason"]):
        cause_data = disease_info.get("causes", [])
        cause_list = "\n".join([f"- {c}" for c in cause_data]) if isinstance(cause_data, list) else f"- {cause_data}"
        return (
            f"### 🔬 Primary Causes of {display_name}\n\n"
            f"The identified causes and environmental drivers for **{display_name}** on **{plant}** are:\n\n"
            f"{cause_list}\n\n"
            f"**Environmental Factors:** Prolonged leaf moisture, high relative humidity, and compromised plant vigor significantly accelerate pathogen development.\n\n"
            f"{DISCLAIMER_TEXT}"
        )

    # 3. Symptoms / Identification intent
    if any(w in msg for w in ["symptom", "sign", "look like", "spot", "identify"]):
        sym_data = disease_info.get("symptoms", [])
        sym_list = "\n".join([f"- {s}" for s in sym_data]) if isinstance(sym_data, list) else f"- {sym_data}"
        return (
            f"### 🔍 Diagnostic Symptoms for {display_name}\n\n"
            f"Characteristic symptoms of **{display_name}** on **{plant}** include:\n\n"
            f"{sym_list}\n\n"
            f"**Inspection Tip:** Closely examine lower foliage and leaf undersides where fungal spores or bacterial ooze first establish.\n\n"
            f"{DISCLAIMER_TEXT}"
        )

    # 4. Danger / Contagion intent
    if any(w in msg for w in ["danger", "spread", "contagious", "neighbor", "other plant", "harmful"]):
        return (
            f"### ⚠️ Contagion & Risk Assessment: {display_name}\n\n"
            f"**Is this dangerous to other plants?**\n"
            f"Yes, spores and bacteria causing **{display_name}** can spread via water splash, wind, and contaminated tools to nearby susceptible plants (especially members of the same botanical family).\n\n"
            f"**Containment Protocol:**\n"
            f"1. **Isolate:** Remove severely diseased leaves immediately in dry weather.\n"
            f"2. **Decontaminate:** Disinfect all garden shears and stakes.\n"
            f"3. **Barrier Spray:** Apply protective copper or sulfur fungicide to neighboring foliage.\n\n"
            f"{DISCLAIMER_TEXT}"
        )

    # Default: Comprehensive Treatment & Action Plan
    treatment_data = disease_info.get("treatment", disease_info.get("organic_treatment", []))
    treatment_list = "\n".join([f"- {t}" for t in treatment_data]) if isinstance(treatment_data, list) else f"- {treatment_data}"

    return (
        f"### 💊 Recommended Action & Treatment for {display_name}\n\n"
        f"Here is the targeted management protocol for **{plant}** affected by **{display_name}**:\n\n"
        f"**Treatment Solutions:**\n"
        f"{treatment_list}\n\n"
        f"**Immediate Steps:**\n"
        f"1. Prune and safely bag all diseased leaves (do not compost infected tissue).\n"
        f"2. Apply suitable target organic or chemical controls according to manufacturer label.\n"
        f"3. Water strictly at the base using drip irrigation to keep foliage dry.\n\n"
        f"{DISCLAIMER_TEXT}"
    )


def process_chat_message(message: str, disease_key: str = None, history: list = None) -> dict:
    """Main entrypoint for chat queries."""
    if not message or not message.strip():
        return {
            "success": False,
            "error": "Empty message received",
            "response": "Please type a question about your plant!"
        }
    
    # Resolve disease context without defaulting to Tomato
    disease_info = _resolve_disease_context(disease_key)
    
    api_key = (
        os.environ.get("GEMINI_API_KEY") or
        os.environ.get("AI_API_KEY") or
        os.environ.get("GOOGLE_API_KEY")
    )
    
    response_text = None
    engine_mode = "offline_knowledge_engine"
    
    if api_key and HAS_GOOGLE_GENAI:
        response_text = _call_gemini_chat_api(api_key, message, disease_info, history or [])
        if response_text:
            engine_mode = "gemini_3.1_flash_lite"
    
    if not response_text:
        response_text = _generate_offline_response(message, disease_info)
    
    return {
        "success": True,
        "response": response_text,
        "disease": disease_info.get("display_name"),
        "raw_disease": disease_key,
        "engine": engine_mode,
        "quick_questions": disease_info.get("quick_questions", [])
    }