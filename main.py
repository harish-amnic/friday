import os
from listener import wait_for_clap
from speech import listen_and_transcribe
from brain import understand_command
from executor import execute
from speaker import speak


def main():
    if not os.environ.get("ANTHROPIC_API_KEY"):
        print("ERROR: ANTHROPIC_API_KEY environment variable not set.")
        print("Run: export ANTHROPIC_API_KEY=your_key_here")
        return

    speak("Friday is online. Clap twice to wake me up.")

    while True:
        try:
            # Step 1: Wait for double clap
            wait_for_clap()

            # Step 2: Acknowledge and listen
            speak("Yes? I'm listening.")

            # Step 3: Record and transcribe voice command
            command_text = listen_and_transcribe()

            if not command_text:
                speak("I didn't catch that. Try again.")
                continue

            # Step 4: Understand the command via Claude
            action = understand_command(command_text)

            # Step 5: Speak the response
            speak(action.get("response", "Done!"))

            # Step 6: Execute the action
            execute(action)

        except KeyboardInterrupt:
            speak("Shutting down. Goodbye!")
            break
        except Exception as e:
            print(f"Error: {e}")
            speak("Something went wrong. Please try again.")


if __name__ == "__main__":
    main()
