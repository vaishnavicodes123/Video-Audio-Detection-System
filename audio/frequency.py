import numpy as np

def dominant_frequency(audio, fs=44100):
    fft = np.fft.fft(audio)
    freqs = np.fft.fftfreq(len(fft), 1/fs)
    idx = np.argmax(np.abs(fft))
    return abs(freqs[idx])
