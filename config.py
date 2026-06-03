# ══════════════════════════════════════════════════════════
#  config.py  —  Edit ONLY this file before running the app
# ══════════════════════════════════════════════════════════

# ── Watsonx credentials ────────────────────────────────────
# Get your API key from: https://cloud.ibm.com/iam/apikeys
# Get your Project ID from: https://dataplatform.cloud.ibm.com
WATSONX_API_KEY  = "YOUR_WATSONX_API_KEY"   # ← paste here
WATSONX_PROJECT_ID = "YOUR_PROJECT_ID"       # ← paste here

# Leave the URL as-is unless your instance is in a different region
WATSONX_URL = "https://us-south.ml.cloud.ibm.com"

# ── Watson Speech-to-Text endpoint ────────────────────────
# IBM Skills Network CloudIDE:  https://sn-watson-stt.labs.skills.network
# Your own Code Engine deploy:  https://<your-stt-app>.us-south.codeengine.appdomain.cloud
STT_BASE_URL = "https://sn-watson-stt.labs.skills.network"

# ── Watson Text-to-Speech endpoint ───────────────────────
# IBM Skills Network CloudIDE:  https://sn-watson-tts.labs.skills.network
# Your own Code Engine deploy:  https://<your-tts-app>.us-south.codeengine.appdomain.cloud
TTS_BASE_URL = "https://sn-watson-tts.labs.skills.network"

# ── Translation target language ───────────────────────────
# Change this to any language you want, e.g. "French", "German", "Arabic"
TARGET_LANGUAGE = "Spanish"

# ── Flask server settings ─────────────────────────────────
FLASK_HOST = "0.0.0.0"
FLASK_PORT = 8000
FLASK_DEBUG = True
