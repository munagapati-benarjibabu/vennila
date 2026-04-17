# speech/speak.py

from gtts import gTTS
import os
import config

def speak(text, lang):
    try:
        if lang not in config.SUPPORTED_LANGUAGES:
            lang = "en"

        tts = gTTS(text=text, lang=lang)
        tts.save(config.OUTPUT_FILE)

        print("🔊 Speaking...")

        os.system(f"afplay {config.OUTPUT_FILE}")

    except Exception as e:
        print(" Speak Error:", e)