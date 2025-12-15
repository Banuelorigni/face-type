# Face-Type: Head Tracking Typing System

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/opencv-4.8-green.svg)
![MediaPipe](https://img.shields.io/badge/mediapipe-0.10-orange.svg)

A real-time head tracking application that enables typing by moving your head to control a cursor on a virtual keyboard. Using computer vision and facial landmark detection, Face-Type tracks your head position through your webcam and lets you type hands-free!

**Note**: This system uses **head/face position tracking** (not eye gaze tracking) for more reliable and intuitive control.

## Features

✨ **Real-time Head Tracking**: Uses MediaPipe Face Mesh to track nose position
⌨️ **Virtual Keyboard**: Full QWERTY keyboard with special keys (SPACE, BACKSPACE, CLEAR)
🎯 **Dwell-Time Typing**: Type by holding cursor on keys for 0.5 seconds
📊 **Visual Feedback**: Progressive color indicators show typing progress
🎥 **Live Camera Preview**: Optional camera feed with debug information
♿ **Accessibility**: Hands-free typing for accessibility needs
🎮 **Intuitive Control**: Move your head to move the cursor - simple and natural!

## Requirements

- Python 3.8 or higher
- Webcam
- Good lighting conditions (for better face detection)

## Installation

1. Clone or download this repository:
```bash
cd /Users/ringo/code/face-type
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install opencv-python==4.8.1.78 mediapipe==0.10.8 numpy==1.24.3
```

## Usage

Run the application:
```bash
python main.py
```

Or make it executable and run directly:
```bash
chmod +x main.py
./main.py
```

## How to Use

1. **Position yourself**: Sit comfortably in front of your webcam with good lighting
2. **Calibration**: The system automatically detects your face and eyes
3. **Typing**: Look at any key on the virtual keyboard
4. **Dwell time**: Keep your gaze on the key for 1.5 seconds
5. **Visual feedback**: The key will change from gray → green as you gaze at it
6. **Key activation**: When the key turns fully green, it will be typed

## Keyboard Layout

```
Numbers:    1  2  3  4  5  6  7  8  9  0
Top row:    Q  W  E  R  T  Y  U  I  O  P
Middle row: A  S  D  F  G  H  J  K  L  ;
Bottom row: Z  X  C  V  B  N  M  ,  .  ?
Special:    SPACE  BACKSPACE  CLEAR
```

## Keyboard Controls

- **`c`**: Toggle camera preview on/off
- **`q`** or **`ESC`**: Quit the application

## Tips for Best Results

1. **Lighting**: Ensure your face is well-lit (front lighting works best)
2. **Distance**: Sit about 50-70cm from the camera
3. **Stability**: Keep your head relatively still while typing
4. **Calibration**: If detection is poor, try adjusting your position or lighting
5. **Practice**: It takes a few minutes to get used to gaze-based typing

## Troubleshooting

### "Could not open camera"
- Check if another application is using the webcam
- Verify your webcam is properly connected
- Try changing the camera index in `main.py` (line 26): `cv2.VideoCapture(0)` → `cv2.VideoCapture(1)`

### "No face detected"
- Improve lighting conditions
- Move closer to the camera
- Ensure your full face is visible in the frame
- Remove any obstructions (glasses with heavy reflections may affect tracking)

### Poor tracking accuracy
- Ensure good, even lighting on your face
- Avoid backlighting (light source behind you)
- Minimize head movements
- Check that your eyes are clearly visible

### Keys not activating
- Look directly at the center of the key
- Hold your gaze steady for the full 1.5 seconds
- Check the yellow gaze indicator is moving correctly

## Technical Details

### Architecture

The application consists of three main components:

1. **`eye_tracker.py`**: Eye tracking module using MediaPipe Face Mesh
   - Detects 468 facial landmarks
   - Tracks iris position in both eyes
   - Calculates normalized gaze coordinates

2. **`virtual_keyboard.py`**: Virtual keyboard interface
   - Renders QWERTY keyboard layout
   - Implements dwell-time detection
   - Manages text input and display

3. **`main.py`**: Main application
   - Orchestrates camera input and display
   - Integrates eye tracking with keyboard
   - Handles user interface and controls

### Eye Tracking Method

The system uses MediaPipe's Face Mesh solution to detect 468 3D facial landmarks, including detailed iris landmarks. By tracking the position of the iris within the eye region, we can estimate where the user is looking on the screen.

**Key landmarks used:**
- Left eye: indices 362, 385, 387, 263, 373, 380
- Right eye: indices 33, 160, 158, 133, 153, 144
- Left iris: indices 474, 475, 476, 477
- Right iris: indices 469, 470, 471, 472

### Gaze Coordinates

Gaze positions are normalized to (0-1) range:
- `x`: 0 (left) to 1 (right)
- `y`: 0 (top) to 1 (bottom)

### Dwell Time

The default dwell time is 1.5 seconds. You can adjust this in `virtual_keyboard.py`:
```python
self.dwell_time = 1.5  # Change this value (in seconds)
```

## Performance

- **FPS**: 20-30 frames per second (depending on hardware)
- **Latency**: ~50-100ms tracking latency
- **Accuracy**: Generally within 50-100 pixels on a 1200x800 display

## Future Enhancements

- [ ] Calibration mode for improved accuracy
- [ ] Multiple keyboard layouts (DVORAK, AZERTY, etc.)
- [ ] Word prediction and auto-complete
- [ ] Adjustable dwell time settings
- [ ] Sound feedback for key presses
- [ ] Export typed text to file
- [ ] Multi-language support
- [ ] Blink detection for additional input
- [ ] Eye fatigue monitoring

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open source and available for personal and educational use.

## Acknowledgments

- **MediaPipe**: Google's MediaPipe framework for face mesh detection
- **OpenCV**: Computer vision library for camera access and image processing
- **NumPy**: Numerical computing library

## Author

Created for accessibility and assistive technology research.

---

**Note**: This is an experimental project. For production accessibility applications, consider using professional-grade eye tracking hardware and software.

