# config.py

OPENROUTER_API_KEY = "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"

ASSISTANT_NAME = "Vennila"

SYSTEM_PROMPT = "You are a helpful multilingual voice assistant named Vennila. Reply in the same language as the user."

SUPPORTED_LANGUAGES = {
    "en": "English",
    "te": "Telugu",
    "hi": "Hindi",
    "ta": "Tamil",
    "kn": "Kannada"
}

ENERGY_THRESHOLD = 300
PAUSE_THRESHOLD = 0.8

OUTPUT_FILE = "output.mp3"