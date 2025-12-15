"""
Configuration file for Face-Type application
Edit these values to customize your experience
"""

# ============================================
# Display Settings
# ============================================
WINDOW_WIDTH = 1200
WINDOW_HEIGHT = 800
KEYBOARD_HEIGHT_RATIO = 0.5  # Keyboard takes up 50% of window height

# Camera preview settings
SHOW_CAMERA_DEFAULT = True
CAMERA_PREVIEW_WIDTH = 280
CAMERA_PREVIEW_HEIGHT = 200

# ============================================
# Typing Settings
# ============================================
DWELL_TIME = 1.5  # Seconds to hold gaze to activate a key (try 1.0 for faster, 2.0 for more precise)
SMOOTHING_FACTOR = 0.3  # 0-1, higher = smoother but slower response

# ============================================
# Camera Settings
# ============================================
CAMERA_INDEX = 0  # Use 0 for default camera, 1 for external webcam
CAMERA_WIDTH = 640
CAMERA_HEIGHT = 480
CAMERA_FPS = 30

# ============================================
# Eye Tracking Settings
# ============================================
MIN_DETECTION_CONFIDENCE = 0.5  # 0-1, higher = more strict face detection
MIN_TRACKING_CONFIDENCE = 0.5   # 0-1, higher = more strict tracking

# ============================================
# Visual Settings
# ============================================
# Color scheme (BGR format)
BACKGROUND_COLOR = (30, 30, 30)
KEYBOARD_BG_COLOR = (40, 40, 40)
KEY_DEFAULT_COLOR = (80, 80, 80)
KEY_ACTIVE_COLOR_START = (100, 255, 255)  # Yellow
KEY_ACTIVE_COLOR_END = (0, 255, 0)        # Green
KEY_BORDER_COLOR = (200, 200, 200)
TEXT_COLOR = (255, 255, 255)
GAZE_CURSOR_COLOR = (0, 255, 255)  # Cyan

# Font settings
FONT_SCALE = 1.2
FONT_THICKNESS = 2

# ============================================
# Keyboard Layout
# ============================================
# You can customize the keyboard layout here
KEYBOARD_LAYOUT = [
    ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
    ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
    ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', ';'],
    ['Z', 'X', 'C', 'V', 'B', 'N', 'M', ',', '.', '?'],
    ['SPACE', 'BACKSPACE', 'CLEAR']
]

# Alternative layouts (uncomment to use)

# DVORAK_LAYOUT = [
#     ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
#     ["'", ',', '.', 'P', 'Y', 'F', 'G', 'C', 'R', 'L'],
#     ['A', 'O', 'E', 'U', 'I', 'D', 'H', 'T', 'N', 'S'],
#     [';', 'Q', 'J', 'K', 'X', 'B', 'M', 'W', 'V', 'Z'],
#     ['SPACE', 'BACKSPACE', 'CLEAR']
# ]

# MINIMAL_LAYOUT = [
#     ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I'],
#     ['J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R'],
#     ['S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z', '!'],
#     ['SPACE', 'BACKSPACE', 'CLEAR']
# ]

# ============================================
# Advanced Settings
# ============================================
# Gaze smoothing (helps reduce jitter)
ENABLE_GAZE_SMOOTHING = True

# Visual feedback
SHOW_GAZE_CURSOR = True
SHOW_PROGRESS_BAR = True
ENABLE_CURSOR_BLINK = True
CURSOR_BLINK_SPEED = 2  # Blinks per second

# Debug mode
DEBUG_MODE = False  # Shows additional debug information

# Performance
FRAME_SKIP = 0  # Skip N frames between processing (0 = no skip, 1 = process every other frame)

# ============================================
# Accessibility Options
# ============================================
HIGH_CONTRAST_MODE = False  # Increase contrast for better visibility
LARGE_TEXT_MODE = False     # Use larger text size
AUDIO_FEEDBACK = False      # Play sound on key press (requires pygame)

