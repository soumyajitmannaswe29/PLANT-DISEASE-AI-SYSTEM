# 🌿 Plant Doctor AI — AI-Powered Plant Disease Detection & Assistant

> **Smarter plant care with AI.**
> Combines deep computer vision (Gemini AI + Local CNN) and contextual agronomic intelligence to detect plant diseases from leaf photos and provide actionable treatment, organic remedies, and prevention protocols.

---

## 🌟 Features & Highlights

- **🌿 Dual-Engine Diagnostic Architecture**:
  - **Primary**: Gemini 3.5 Flash Lite Cloud Vision for highly accurate, zero-shot symptom interpretation.
  - **Secondary**: Gemini 3.6 Flash fallback inspection.
  - **Offline Fallback**: TensorFlow/Keras EfficientNet CNN trained on 39 crop conditions for instant, private offline inference.
- **⚡ Advanced Metrics & Quality Checks**:
  - Genuine probability distribution and neural Top-3 candidate matching.
  - Pre-inference image quality checks for darkness, overexposure, and low resolution/blur.
- **📱 Mobile-First UI/UX**:
  - **📷 Native Device Camera**: One-tap leaf capture using device camera with environment/rear-facing preference (`accept="image/*" capture="environment"`).
  - **🖼️ Photo Gallery**: Select from Android/iOS gallery or computer filesystem.
  - **🖱️ Drag & Drop**: Smooth drag-and-drop zone with animated drop states on desktop.
- **🔍 Live Leaf Preview & Scanning Overlay**: High-res preview, file verification, and animated radar scanning feedback.
- **📋 Comprehensive Agronomic Reports**: Structured tabs for Symptoms, Causes & Pathogens, Immediate Treatment (Organic + Chemical), Long-Term Prevention, and Agricultural Extension guidance.
- **💬 Context-Aware Plant Doctor Chatbot**:
  - Conversational assistant that inherently knows the diagnosed plant and disease.
  - Generates specific answers for treatment timing, organic sprays, pruning, and prevention.
  - Smart intent parsing ("What should I do?", "Will it spread?").
- **🛡️ Secure & Optimized**:
  - Zero API keys exposed in the frontend.
  - Automatic background storage cleanup routine purges stale leaf uploads.

---

## 🚀 Quick Start Guide

### 1. Prerequisites
- Python 3.11 or 3.12 (or virtual environment)
- Pre-trained model `models/Plant_disease_pwp.keras` (already present in the repository)

### 2. Environment Setup

Using `uv` (recommended) or standard `venv`:

```bash
# Create virtual environment with Python 3.11
uv venv --python 3.11 .venv

# Activate virtual environment
# On Windows:
.venv\Scripts\activate
# On Linux/macOS:
source .venv/bin/activate

# Install dependencies
uv pip install -r requirements.txt
# OR
pip install flask tensorflow numpy pillow python-dotenv requests google-genai
```

### 3. Configure Gemini AI (Optional but Recommended)

The application works offline using the local CNN. For state-of-the-art Cloud Vision and Chatbot features:

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Add your actual API key:
   ```ini
   GEMINI_API_KEY=your_actual_api_key_here
   ```

### 4. Run the Application

```bash
python app.py
```

Console output will display:
```
=================================================================
🌿 PLANT DOCTOR AI - SERVER INITIALIZED
=================================================================
• Local Desktop Access:  http://localhost:5000
• Mobile Wi-Fi Access:   http://<YOUR_PC_IP>:5000
• Binding to all interfaces: 0.0.0.0
=================================================================
```

---

## 📱 Accessing from Mobile Phone (Same Wi-Fi)

1. Make sure your computer and smartphone are connected to the **same Wi-Fi network**.
2. Note your computer's local IP displayed in the console (e.g. `http://192.168.1.15:5000`).
3. On your smartphone's browser (Safari, Chrome, etc.), navigate to:
   ```
   http://<YOUR_PC_IP>:5000
   ```
4. Tap **📷 Take Photo** to open your phone's camera, snap a photo of an affected leaf, and tap **🌿 Analyze Plant**!

> **Windows Firewall Tip**: If your phone cannot connect, allow Python through Windows Firewall on **Private Networks** in `Windows Security -> Firewall & Network Protection -> Allow an app through firewall`.

---

## 📂 System Architecture Flow

```mermaid
graph TD
    A[User Upload / Camera Capture] --> B[Image Quality & Validation Check]
    B --> C{Gemini Cloud API Reachable?}
    
    C -->|Yes| D[Gemini 3.5 Flash Lite Vision]
    D -->|Failure| E[Gemini 3.6 Flash Fallback]
    
    C -->|No / Fallback| F[Local TensorFlow CNN]
    E -->|Failure| F
    
    F --> G[Logit Softmax Transformation]
    G --> H[Offline Disease Knowledge Base]
    
    D --> I[Structured Diagnostic JSON]
    E --> I
    H --> I
    
    I --> J[Flask Backend Response]
    J --> K[Frontend Results Dashboard & Engine Badges]
    K --> L[Context-Aware Plant Doctor Chatbot]
```

## 📂 Project Structure

```
Plant-Disease-Recognition-System-main/
│
├── app.py                  # Main Flask backend (Pipeline routing, endpoint API, cleanup)
├── disease_knowledge.py    # Structured agronomic database (39 crop classes)
├── chatbot_engine.py       # Gemini 3.1 Flash context-aware chatbot & vision fallback
├── test_app.py             # Comprehensive test suite (11 test cases)
├── requirements.txt        # Python dependencies
├── models/
│   └── Plant_disease_pwp.keras  # Local EfficientNetB4 CNN Fallback
├── static/
│   ├── css/style.css       # Production UI/UX layout
│   ├── js/app.js           # Async frontend inference, dom updates & chat logic
│   └── images/             # UI assets & logos
├── templates/
│   └── home.html           # Modern responsive single-page dashboard
└── uploadimages/           # Auto-managed secure temporary uploads
```

---

## 🌿 Safety & Agricultural Disclaimer

*Plant Doctor AI provides general diagnostic and agronomic guidance. For commercial agricultural operations, widespread blights, or regulated quarantine pathogens, always consult your local certified agricultural extension service and adhere strictly to chemical label safety standards.*
