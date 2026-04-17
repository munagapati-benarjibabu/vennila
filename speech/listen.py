import speech_recognition as sr
import config


def listen():
    r = sr.Recognizer()
    r.energy_threshold = config.ENERGY_THRESHOLD
    r.pause_threshold = config.PAUSE_THRESHOLD

    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        return text

    except:
        return ""