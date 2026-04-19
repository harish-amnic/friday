import sounddevice as sd
import numpy as np
import whisper
import tempfile
import scipy.io.wavfile as wav

SAMPLE_RATE = 16000
RECORD_SECONDS = 5
MODEL_SIZE = "base"  # Options: tiny, base, small, medium, large

# Load Whisper model once
print("Loading Whisper model...")
model = whisper.load_model(MODEL_SIZE)


def record_audio(duration=RECORD_SECONDS):
    """Records audio from microphone and returns as numpy array."""
    print(f"Recording for {duration} seconds... Speak now!")
    audio = sd.rec(int(duration * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype='float32')
    sd.wait()
    print("Recording complete.")
    return audio.flatten()


def transcribe(audio: np.ndarray) -> str:
    """Transcribes audio array to text using Whisper."""
    with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
        wav.write(f.name, SAMPLE_RATE, (audio * 32767).astype(np.int16))
        result = model.transcribe(f.name)
    return result["text"].strip()


def listen_and_transcribe() -> str:
    """Records audio and returns transcribed text."""
    audio = record_audio()
    text = transcribe(audio)
    print(f"You said: {text}")
    return text
