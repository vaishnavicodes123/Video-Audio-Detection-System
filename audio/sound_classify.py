def classify_sound(db, freq):
    if db < 30:
        return "Silence"
    elif freq < 300:
        return "Human Voice"
    elif freq > 1000:
        return "Horn / Sharp Sound"
    else:
        return "Ambient Noise"
