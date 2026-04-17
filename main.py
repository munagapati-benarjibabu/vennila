from speech.listen import listen
from utils.language import detect_language
from ai.brain import get_response
from speech.speak import speak


def main():
    print("🤖 Vennila Started...")

    while True:
        user_input = listen()

        if not user_input:
            continue

        if user_input.strip().lower() in {"exit", "quit", "bye"}:
            print("Vennila: Goodbye! 👋")
            speak("Goodbye!", "en")
            break

        print("User:", user_input)

        lang = detect_language(user_input)

        response = get_response(user_input)

        print("Vennila:", response)

        speak(response, lang)


if __name__ == "__main__":
    main()