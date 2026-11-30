KNOWN_WIDTH = {
    "person": 0.5,
}

FOCAL_LENGTH = 600

def estimate_distance(label, pixel_width):
    if label not in KNOWN_WIDTH or pixel_width <= 0:
        return None
    return round((KNOWN_WIDTH[label] * FOCAL_LENGTH) / pixel_width, 2)
