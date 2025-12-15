# Face-Type Architecture

## System Overview

Face-Type is a modular eye-tracking application consisting of three main components that work together to enable gaze-based typing.

```
┌─────────────────────────────────────────────────────────────┐
│                      Face-Type System                        │
├─────────────────────────────────────────────────────────────┤
│                                                               │
│  ┌──────────────┐      ┌──────────────┐      ┌───────────┐ │
│  │   Camera     │──────▶│ Eye Tracker  │──────▶│ Virtual   │ │
│  │   Input      │      │   Module     │      │ Keyboard  │ │
│  └──────────────┘      └──────────────┘      └───────────┘ │
│        │                      │                      │       │
│        │                      │                      │       │
│        ▼                      ▼                      ▼       │
│  ┌──────────────────────────────────────────────────────┐  │
│  │            Main Application (main.py)                │  │
│  │         - Coordinates all components                 │  │
│  │         - Manages display and user interface         │  │
│  └──────────────────────────────────────────────────────┘  │
│                              │                               │
│                              ▼                               │
│                     ┌────────────────┐                      │
│                     │  Display Window │                      │
│                     │  - Camera Feed  │                      │
│                     │  - Gaze Cursor  │                      │
│                     │  - Keyboard UI  │                      │
│                     │  - Text Output  │                      │
│                     └────────────────┘                      │
└─────────────────────────────────────────────────────────────┘
```

## Component Details

### 1. Eye Tracker (`eye_tracker.py`)

**Purpose**: Detect facial landmarks and calculate gaze direction

**Technology**: MediaPipe Face Mesh
- Detects 468 facial landmarks in real-time
- Tracks iris position in both eyes
- Computes normalized gaze coordinates

**Flow**:
```
Raw Frame → RGB Conversion → Face Mesh Detection → Landmark Extraction
                                                           ↓
Gaze Coordinates ← Normalization ← Average Eyes ← Iris Position
```

**Key Methods**:
- `get_eye_position(frame)`: Returns (x, y) gaze coordinates
- `draw_debug_info(frame, gaze_pos)`: Adds visual debugging
- `_get_landmark_center(...)`: Calculates center of landmark groups

**Landmarks Used**:
```
Face Mesh (468 points total)
    ├── Left Eye (6 landmarks): 362, 385, 387, 263, 373, 380
    ├── Right Eye (6 landmarks): 33, 160, 158, 133, 153, 144
    ├── Left Iris (4 landmarks): 474, 475, 476, 477
    └── Right Iris (4 landmarks): 469, 470, 471, 472
```

### 2. Virtual Keyboard (`virtual_keyboard.py`)

**Purpose**: Render keyboard UI and handle gaze-based input

**Features**:
- QWERTY keyboard layout
- Dwell-time detection (default: 1.5 seconds)
- Visual feedback (progressive color change)
- Text buffer management

**Flow**:
```
Gaze Position → Key Detection → Dwell Time Check → Key Activation
                                        ↓
                               Visual Feedback (color change)
```

**Key Methods**:
- `get_key_at_position(x, y)`: Returns key under gaze
- `update_gaze(gaze_pos)`: Updates dwell timer and checks activation
- `draw(frame, gaze_pos)`: Renders keyboard and UI
- `_handle_key_press(key)`: Processes key activation

**State Machine**:
```
┌─────────────┐
│  No Gaze    │◀──────────────┐
└─────────────┘               │
       │                      │
       │ Gaze on Key          │
       ▼                      │
┌─────────────┐               │
│   Dwelling  │               │ Gaze moves
│   (0-1.5s)  │               │ or lost
└─────────────┘               │
       │                      │
       │ 1.5s elapsed         │
       ▼                      │
┌─────────────┐               │
│Key Activated│───────────────┘
└─────────────┘
```

### 3. Main Application (`main.py`)

**Purpose**: Orchestrate all components and manage user interface

**Responsibilities**:
- Initialize camera and components
- Main event loop
- Display composition
- User input handling (keyboard controls)
- Resource cleanup

**Display Layout**:
```
┌─────────────────────────────────────────────────────────┐
│  Typed Text Area                        Camera Preview   │
│  "Hello World_"                         ┌──────────┐    │
│                                         │  👤 Face  │    │
│                                         │          │    │
│                                         └──────────┘    │
├─────────────────────────────────────────────────────────┤
│  Instructions: Look at a key for 1.5s to type           │
├─────────────────────────────────────────────────────────┤
│  ┌───┬───┬───┬───┬───┬───┬───┬───┬───┬───┐            │
│  │ 1 │ 2 │ 3 │ 4 │ 5 │ 6 │ 7 │ 8 │ 9 │ 0 │            │
│  ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤            │
│  │ Q │ W │ E │ R │ T │ Y │ U │ I │ O │ P │            │
│  ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤            │
│  │ A │ S │ D │ F │ G │ H │ J │ K │ L │ ; │  ⊕ ← Gaze  │
│  ├───┼───┼───┼───┼───┼───┼───┼───┼───┼───┤            │
│  │ Z │ X │ C │ V │ B │ N │ M │ , │ . │ ? │            │
│  ├───────┴───────┴───────┴───────┴───────┤            │
│  │  SPACE  │ BACKSPACE │   CLEAR         │            │
│  └─────────┴───────────┴─────────────────┘            │
└─────────────────────────────────────────────────────────┘
```

## Data Flow

### Complete Pipeline

```
1. Camera Capture
   └─→ OpenCV: cv2.VideoCapture(0)
       └─→ 640x480 @ 30fps

2. Frame Processing
   └─→ Mirror frame (cv2.flip)
       └─→ Eye Tracker processes frame

3. Eye Tracking
   └─→ MediaPipe Face Mesh
       ├─→ Detect 468 landmarks
       ├─→ Extract iris positions
       └─→ Calculate gaze (x, y)

4. Gaze Mapping
   └─→ Normalize coordinates (0-1)
       └─→ Map to screen space (1200x800)
           └─→ Determine key under gaze

5. Dwell Detection
   └─→ Check if same key as previous frame
       ├─→ Yes: Increment timer
       │   └─→ Timer > 1.5s? → Activate key
       └─→ No: Reset timer

6. Visual Feedback
   └─→ Render keyboard
       ├─→ Color keys based on dwell progress
       ├─→ Draw gaze cursor
       ├─→ Display typed text
       └─→ Show camera preview

7. Display
   └─→ cv2.imshow() → Show to user
       └─→ Loop back to step 1
```

## Performance Characteristics

| Metric | Value | Notes |
|--------|-------|-------|
| Frame Rate | 20-30 FPS | Depends on hardware |
| Tracking Latency | 50-100ms | Eye to cursor |
| Typing Speed | ~20 WPM | With practice |
| CPU Usage | 30-60% | Single core |
| Memory | ~300MB | Including MediaPipe models |
| Accuracy | ±50-100px | On 1200x800 display |

## Configuration

See `config.py` for customizable parameters:
- Display dimensions
- Dwell time
- Camera settings
- Eye tracking sensitivity
- Visual appearance
- Keyboard layout

## Dependencies

```
opencv-python (4.8.1.78)
    └─→ Camera capture, image processing, display

mediapipe (0.10.8)
    └─→ Face mesh detection, landmark tracking

numpy (1.24.3)
    └─→ Numerical operations, array manipulation
```

## Extension Points

The architecture is designed to be extensible:

1. **Custom Keyboards**: Modify `KEYBOARD_LAYOUT` in `config.py`
2. **Alternative Input**: Replace `eye_tracker.py` with other gaze solutions
3. **Output Handlers**: Extend `_handle_key_press()` to add features
4. **Calibration**: Add calibration phase before main loop
5. **Word Prediction**: Integrate NLP models for auto-complete

## Error Handling

```
Camera Failure
    └─→ Graceful error message
        └─→ Suggest troubleshooting steps

No Face Detected
    └─→ Show warning on screen
        └─→ Continue attempting detection

Gaze Loss
    └─→ Reset dwell timer
        └─→ Clear current key selection

System Interrupts
    └─→ Cleanup resources
        └─→ Release camera
        └─→ Close windows
```

## Future Enhancements

1. **Calibration Module**: Personalized gaze mapping
2. **Blink Detection**: Additional input method
3. **Eye Fatigue Detection**: Health monitoring
4. **Word Prediction**: AI-powered suggestions
5. **Multi-language**: International keyboard layouts
6. **Gesture Support**: Head movements for navigation
7. **Data Logging**: Analytics and improvement tracking

## Testing

Test components independently:

```bash
# Test camera
python test_camera.py

# Test eye tracking (create test script)
python -c "from eye_tracker import EyeTracker; import cv2; ..."

# Full integration
python main.py
```

## References

- [MediaPipe Face Mesh](https://google.github.io/mediapipe/solutions/face_mesh.html)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Eye Tracking Research](https://en.wikipedia.org/wiki/Eye_tracking)

