from flask import Flask, render_template, Response, jsonify
import cv2
import time
import numpy as np

from video.camera import get_camera
from video.object_detection import detect_objects

import audio.audio_stream as audio_stream
from audio.audio_level import calculate_db
from audio.frequency import dominant_frequency
from audio.sound_classify import classify_sound

# -------------------------
# GLOBALS
# -------------------------
app = Flask(__name__)

# Initialize camera safely
try:
    camera = get_camera()
    print("✅ Camera initialized successfully")
except Exception as e:
    camera = None
    print("❌ Camera initialization failed:", e)

# -------------------------
# START AUDIO
# -------------------------
try:
    audio_stream_instance = audio_stream.start_audio_stream()
    print("✅ Audio stream started")
except Exception as e:
    print("❌ Audio error:", e)

# -------------------------
# SAFE CONVERTER
# -------------------------
def safe(v):
    if isinstance(v, (np.float32, np.float64)):
        return float(v)
    return v

# -------------------------
# VIDEO STREAM
# -------------------------

def generate_frames():
    global camera

    frame_count = 0
    detections = []

    if camera is None or not camera.isOpened():
        print("❌ Camera is not available")
        return

    print("🎥 Video streaming started")

    while True:
        ret, frame = camera.read()

        # Handle camera frame errors
        if not ret or frame is None:
            print("⚠️ Unable to read camera frame")
            time.sleep(0.1)
            continue

        frame_count += 1

        # Resize frame
        frame = cv2.resize(frame, (640, 480))

        # Run object detection every 5 frames
        if frame_count % 5 == 0:
            try:
                detections = detect_objects(frame)
            except Exception as e:
                print("❌ Object detection error:", e)

        # Draw detection boxes
        for label, _, (x1, y1, x2, y2) in detections:

            cv2.rectangle(
                frame,
                (int(x1), int(y1)),
                (int(x2), int(y2)),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                str(label),
                (int(x1), max(20, int(y1) - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        # Encode frame as JPEG
        ret, jpeg = cv2.imencode(".jpg", frame)

        if not ret:
            continue

        # Send frame to browser
        yield (
            b"--frame\r\n"
            b"Content-Type: image/jpeg\r\n\r\n" +
            jpeg.tobytes() +
            b"\r\n"
        )

# -------------------------
# ROUTES
# -------------------------
@app.route("/")
def index():
    db = calculate_db(audio_stream.audio_buffer)
    freq = dominant_frequency(audio_stream.audio_buffer)
    sound = classify_sound(db, freq)

    return render_template(
        "index.html",
        db=safe(round(db, 2)),
        freq=safe(round(freq, 2)),
        sound=sound
    )

@app.route("/video")
def video():
    return Response(
        generate_frames(),
        mimetype="multipart/x-mixed-replace; boundary=frame"
    )

@app.route("/audio_data")
def audio_data():
    db = calculate_db(audio_stream.audio_buffer)
    freq = dominant_frequency(audio_stream.audio_buffer)
    sound = classify_sound(db, freq)

    return jsonify({
        "db": safe(round(db, 2)),
        "freq": safe(round(freq, 2)),
        "sound": sound
    })

# -------------------------
# MAIN
# -------------------------
if __name__ == "__main__":
    print("🚀 Starting Flask server...")

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False,
        use_reloader=False,
        threaded=True
    )

    print("❌ Flask server stopped!")