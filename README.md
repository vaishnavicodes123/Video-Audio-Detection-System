# Audio-Video Detection System

A real-time audio and video monitoring system built using Python. The project captures live camera footage and analyzes surrounding sounds to provide useful audio information.

## Features

- **Live Video Monitoring:** Captures real-time video using a webcam.
- **Object Detection:** Detects objects from the live camera feed.
- **Sound Level Measurement:** Measures the surrounding sound level in decibels (dB).
- **Frequency Analysis:** Identifies the dominant audio frequency (Hz).
- **Sound Classification:** Classifies sounds based on audio characteristics.
- **Live Dashboard:** Displays camera footage and audio analysis through a Flask web application.

## Technologies Used

- Python
- Flask
- OpenCV
- NumPy
- SoundDevice
- HTML
- CSS
- JavaScript

## Project Structure

```text
video_audio_detection/
│
├── app.py
├── audio/
│   ├── audio_stream.py
│   ├── audio_level.py
│   ├── frequency.py
│   └── sound_classify.py
│
├── video/
│   ├── camera.py
│   └── object_detection.py
│
├── templates/
│   └── index.html
│
├── .gitignore
└── README.md
```

*Note: Update the structure if your actual project contains additional files.*

## Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Open the project folder**

```bash
cd video_audio_detection
```

**3. Install the required dependencies**

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

Otherwise, install the main dependencies:

```bash
pip install flask opencv-python numpy sounddevice
```

Install any additional packages required by your object detection and sound classification modules.

**4. Run the application**

```bash
python app.py
```

**5. Open the application**

Visit:

```text
http://127.0.0.1:5000/
```

Allow camera and microphone access if prompted.

## Application

The web dashboard provides live camera monitoring and displays sound level, dominant frequency, and sound classification.

## Future Improvements

- Improve sound classification accuracy.
- Enhance object detection performance.
- Add noise threshold alerts.
- Improve real-time monitoring and visualization.

---

**Developed by:** Vaishnavi Midgule

**Project:** Audio-Video Detection System
