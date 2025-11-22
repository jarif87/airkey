# AirKey – Hand Gesture Virtual Keyboard

AirKey is a real-time virtual keyboard that allows you to type using hand gestures in front of your webcam — no physical keyboard required! Using computer vision and finger tracking, you can hover over keys and pinch (bring index and middle finger close) to "click" and type.
Perfect for touchless interfaces, accessibility projects or just a cool weekend demo!

## Features
- Full QWERTY layout (3 rows + large Backspace)
- Real-time hand tracking using MediaPipe via cvzone
- Visual feedback: Hover (red), Click (cyan), Normal (dark gray)
- Pinch-to-click mechanism (distance between index and middle finger)
- Click debouncing to prevent repeated inputs
- Live typed text display at the top
- Press C to clear text, Q to quit

## Requirements
```
mediapipe
cvzone
opencv-contrib-python
```
## Installation
1. Clone this repository:
```
git clone https://github.com/jarif87/airkey.git
cd airkey
```
2. Install dependencies:
```
pip install -r requirements.txt
```
3. Run the virtual keyboard:
```
python main.py
```
## How to Use
- Run the script
- Position your right hand in front of the webcam
- Move your index finger over a key → it turns red (hover)
- Bring your index and middle fingers close together (< 40px distance) → key turns cyan and is typed!
- To delete: hover over the big BACK button and pinch
- Controls:
    - C → Clear all text
    - Q → Quit the application

### Star this repo if you liked it
### Feel free to contribute or use it in your own projects