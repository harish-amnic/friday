import sys
import re
import random
from brain import understand_command
from executor import execute
from speaker import speak

WAKE_RESPONSES = [
    "Yeah, what's up?",
    "Yes boss, I'm listening.",
    "Go ahead.",
    "At your service.",
    "What can I do for you?",
]

SLEEP_PHRASES = {"goodbye friday", "go to sleep", "sleep", "that's all", "bye friday"}

WAKE_WORD_PATTERN = re.compile(r"^(hey\s+friday[,.]?\s*)", re.IGNORECASE)


def strip_wake_word(text: str) -> str:
    return WAKE_WORD_PATTERN.sub("", text).strip()


def run_command(command_text: str):
    command_text = strip_wake_word(command_text)
    action = understand_command(command_text)
    speak(action.get("response", "Done!"))
    execute(action)


def interactive_loop():
    print("Friday is ready. Type your command (or 'quit' to exit).")
    while True:
        try:
            text = input("\n> ").strip()
            if not text:
                continue
            if text.lower() in ("quit", "exit"):
                print("Goodbye!")
                break
            run_command(text)
        except KeyboardInterrupt:
            print("\nGoodbye!")
            break


def voice_loop():
    from listener import wait_for_wake_word
    from speech import listen_and_transcribe

    print("Friday is ready. Listening silently...")

    while True:
        try:
            wait_for_wake_word()
            speak(random.choice(WAKE_RESPONSES))

            # Keep listening until sleep phrase or silence
            while True:
                command_text = listen_and_transcribe()
                if not command_text:
                    continue
                if command_text.lower().strip() in SLEEP_PHRASES:
                    speak("Going to sleep. Clap to wake me.")
                    break
                run_command(command_text)

        except KeyboardInterrupt:
            speak("Shutting down. Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
            speak("Something went wrong. Please try again.")


def main():
    if "--voice" in sys.argv:
        voice_loop()
        return

    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if args:
        run_command(" ".join(args))
        return

    interactive_loop()

if __name__ == "__main__":
    main()
