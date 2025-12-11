🖐️ Hand Gesture Control System

A complete AI-powered gesture recognition system built using OpenCV + MediaPipe + PyAutoGUI, enabling:

🎮 GESTURE COMMANDS

Slide navigation (Next / Previous)

Play / Pause media

Volume up / Volume down

Brightness control

Scroll up / Scroll down

🖱️ VIRTUAL AI MOUSE

Move mouse cursor using your index finger

Auto-smooth cursor movement

Click by touching thumb + index

🚀 Features
✋ 1. Gesture-Based System Control

Using hand landmarks, the system detects:

✊ Number of fingers raised

⬆️ Hand vertical position (up / down)

⬅️➡️ Hand horizontal position (left / center / right)

✋ Thumb movement

🤚 Combined gesture logic

And maps them to actions:

Gesture	Action
2 fingers up + hand up + right side	➡️ Next Slide
2 fingers up + hand up + left side	⬅️ Previous Slide
5 fingers up + center	⏯️ Play / Pause
Thumb up	🔆 Brightness +
Thumb down	🔅 Brightness -
4 fingers up (hand up)	🔽 Scroll Down
4 fingers up (hand down)	🔼 Scroll Up
Less than 2 fingers + right side	🔊 Volume Up
Less than 2 fingers + left side	🔉 Volume Down

All gestures need to be held for 0.3s to avoid false triggers.

🖱️ 2. Virtual AI Mouse Control

Control your mouse cursor using hand gestures:

Index finger tip = Mouse pointer

Touch thumb + index = Click

Smooth cursor movement using exponential smoothing

Works on any screen size (auto-detects resolution)

Gesture	Action
Move index finger	🖱️ Move cursor
Touch thumb + index	👆 Click
🛠️ Technologies Used
Library	Purpose
OpenCV	Reading webcam frames, drawing overlays
MediaPipe Hands	21 hand landmarks detection
PyAutoGUI	Mouse control, keyboard control, volume/brightness scroll
Time module	Gesture hold logic
📦 Installation
pip install opencv-python mediapipe pyautogui

▶️ How to Run
🖐️ Gesture Control System
python gesture_control.py

🖱️ AI Mouse Control
python ai_mouse.py


Press Q anytime to exit.

📁 Project Structure
📂 Hand-Gesture-Control
│
├── gesture_control.py     # System controls (slides, brightness, volume, etc.)
├── ai_mouse.py            # Virtual AI mouse controller
└── README.md

🧠 System Logic (How It Works)
🔹 21 MediaPipe Hand Landmarks

The system reads:

Wrist → landmark 0

Thumb tip → landmark 4

Index tip → landmark 8

Middle tip → 12

Ring tip → 16

Pinky tip → 20

🔹 Finger Count

Each finger is "UP" if tip is above knuckle.

🔹 Vertical / Horizontal Hand Position

Used to determine special gestures:

Hand Up → Next / Previous Slide

Hand Down → Scroll Up

Right Side → Volume Up

Left Side → Volume Down

🔹 Gesture Hold Time

A gesture activates only if held for 0.3–0.5 seconds.

🔹 Virtual Mouse Logic

Normalize landmark to screen coordinates

Apply smoothing

Move cursor with PyAutoGUI

Click when thumb touches index