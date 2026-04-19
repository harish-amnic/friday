import sounddevice as sd
import speech_recognition as sr

SAMPLE_RATE = 16000
CHUNK_SECONDS = 2
WAKE_WORD = "jarvis"


def wait_for_wake_word():
    recognizer = sr.Recognizer()
    print(f"Listening for wake word '{WAKE_WORD}'...")

    while True:
        audio_data = sd.rec(
            int(CHUNK_SECONDS * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="int16"
        )
        sd.wait()
        audio = sr.AudioData(audio_data.tobytes(), SAMPLE_RATE, 2)

        try:
            text = recognizer.recognize_google(audio).lower()
            if WAKE_WORD in text:
                print(f"Wake word detected!")
                return
        except sr.UnknownValueError:
            pass
        except sr.RequestError as e:
            print(f"Recognition error: {e}")
