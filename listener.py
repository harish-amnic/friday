import sounddevice as sd
import numpy as np

SAMPLE_RATE = 44100
CHUNK_DURATION = 0.1  # seconds per chunk
CLAP_THRESHOLD = 0.3  # audio amplitude threshold to detect a clap
CLAP_COUNT_REQUIRED = 2  # number of claps needed to trigger
CLAP_WINDOW = 1.5  # seconds within which both claps must happen


def wait_for_clap():
    """Blocks until the user claps twice, then returns."""
    print("Listening for clap trigger...")

    clap_times = []
    chunk_size = int(SAMPLE_RATE * CHUNK_DURATION)

    with sd.InputStream(samplerate=SAMPLE_RATE, channels=1, dtype='float32') as stream:
        while True:
            audio_chunk, _ = stream.read(chunk_size)
            amplitude = np.max(np.abs(audio_chunk))

            if amplitude > CLAP_THRESHOLD:
                import time
                now = time.time()
                clap_times.append(now)

                # Keep only claps within the window
                clap_times = [t for t in clap_times if now - t <= CLAP_WINDOW]

                if len(clap_times) >= CLAP_COUNT_REQUIRED:
                    print("Clap detected! Waking up Friday...")
                    return
