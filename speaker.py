import subprocess


def speak(text: str):
    """Uses Mac's built-in 'say' command to speak text aloud."""
    print(f"Friday: {text}")
    subprocess.Popen(["say", "-v", "Samantha", text])
