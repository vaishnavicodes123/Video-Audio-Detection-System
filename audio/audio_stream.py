
import sounddevice as sd
import numpy as np

audio_buffer = np.zeros(1024)
audio_stream = None

def audio_callback(indata, frames, time, status):
    global audio_buffer
    audio_buffer = indata[:, 0].copy()

def start_audio_stream():
    global audio_stream

    audio_stream = sd.InputStream(
        channels=1,
        samplerate=44100,
        blocksize=1024,
        callback=audio_callback
    )

    audio_stream.start()
    print("✅ Audio stream started successfully")

    return audio_stream
