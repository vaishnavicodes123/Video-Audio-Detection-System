import cv2

# Load Haar Cascade (person/face)
cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

def detect_objects(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    objects = cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5)

    detections = []
    for (x, y, w, h) in objects:
        detections.append(("Person", 0.0, (x, y, x + w, y + h)))

    return detections
