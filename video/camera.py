
import cv2
import time

def get_camera():
    print("📷 Initializing camera...")

    # Try DirectShow first on Windows
    for index in [0, 1, 2]:
        print(f"Trying camera index {index}...")

        cap = cv2.VideoCapture(index, cv2.CAP_DSHOW)

        if cap.isOpened():
            time.sleep(1)

            ret, frame = cap.read()

            if ret and frame is not None:
                print(f"✅ Camera opened successfully at index {index}")
                print("Camera resolution:", frame.shape)
                return cap

            print(f"⚠️ Camera {index} opened but frame not received")

        cap.release()

    raise RuntimeError(
        "❌ Camera could not be opened. "
        "Check camera permissions, USB connection and camera availability."
    )
