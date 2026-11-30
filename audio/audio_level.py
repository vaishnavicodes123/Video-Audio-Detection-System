import numpy as np

def calculate_db(audio):
    rms = np.sqrt(np.mean(audio ** 2))
    db = 20 * np.log10(rms + 1e-6)
    return round(db, 2)
