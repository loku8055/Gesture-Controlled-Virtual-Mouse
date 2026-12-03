# Gesture-Controlled Virtual Mouse

A touchless computer-vision and voice-controlled desktop assistant that translates real-time hand gestures and voice commands into mouse, system, and browser actions.

## Problem
Standard mouse and keyboard input requires physical contact and is limiting for accessibility use cases, presentations, or hands-free workflows.

## Tech Stack
- **Computer Vision & Gestures:** Python, OpenCV, MediaPipe Hands (`0.10.14`)
- **System & Input Control:** PyAutoGUI, pynput, pycaw (Windows audio), screen-brightness-control
- **Voice Assistant:** SpeechRecognition (Google Speech API), pyttsx3 (`sapi5`)
- **Local Web UI:** Eel (`localhost:27005`), HTML/CSS/JavaScript

## Features
- **Hand Gesture Controls:** Cursor movement (with piecewise motion dampening), left/right/double click, drag-and-drop, vertical/horizontal scroll, system volume, and screen brightness.
- **Noise Filtering:** 5-frame temporal debouncing (`frame_count > 4`) and pinch quantization (`pinch_threshold = 0.3`).
- **Voice & Chat Assistant:** Wake-word voice/text commands for Google search, Google Maps lookup, local file navigation, copy/paste, and launching/stopping gesture recognition.
- **Live Localhost Feed:** Start/stop camera toggle and live landmark-annotated video stream embedded in the `localhost:27005` web UI.

## How to Run
1. Install dependencies:
   ```bash
   pip install pyttsx3 SpeechRecognition pynput pyautogui wikipedia opencv-python mediapipe==0.10.14 comtypes pycaw screen-brightness-control eel pyaudio
   ```
2. Start the app (web UI + voice/chat + camera toggle):
   ```bash
   cd src
   python Proton.py
   ```
3. Open `http://localhost:27005/index.html` in your browser and click **Start Camera** (or run `Gesture_Controller.GestureController().start()` directly).

## Results
- Supports real-time 2-hand landmark tracking (`max_num_hands=2`, `min_detection_confidence=0.5`, `min_tracking_confidence=0.5`).
- Supports 10+ gesture and voice-controlled desktop actions out of the box.

## Author
- **loku8055** — [GitHub](https://github.com/loku8055)
