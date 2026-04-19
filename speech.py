import sounddevice as sd
import numpy as np
import speech_recognition as sr

SAMPLE_RATE = 16000
CHUNK_DURATION = 0.1       # seconds per chunk
SILENCE_THRESHOLD = 0.01   # amplitude below this = silence
SILENCE_TIMEOUT = 2.0      # stop after this many seconds of silence
MAX_DURATION = 15.0        # hard cap


def listen_and_transcribe() -> str:
    print("Listening... (stops after 2s silence)")

    chunks = []
    silence_duration = 0.0
    chunk_size = int(SAMPLE_RATE * CHUNK_DURATION)
    started = False

    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype="int16") as stream:
        while True:
            chunk, _ = stream.read(chunk_size)
            amplitude = np.max(np.abs(chunk)) / 32768.0

            if amplitude > SILENCE_THRESHOLD:
                started = True
                silence_duration = 0.0
                chunks.append(chunk.copy())
            elif started:
                silence_duration += CHUNK_DURATION
                chunks.append(chunk.copy())
                if silence_duration >= SILENCE_TIMEOUT:
                    break

            if sum(len(c) for c in chunks) / SAMPLE_RATE >= MAX_DURATION:
                break

    if not chunks:
        return ""

    audio_data = np.concatenate(chunks, axis=0)
    audio = sr.AudioData(audio_data.tobytes(), SAMPLE_RATE, 2)

    recognizer = sr.Recognizer()
    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        return ""
    except sr.RequestError as e:
        print(f"Speech recognition error: {e}")
        return ""
