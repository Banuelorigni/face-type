# Face-Type Usage Guide

A step-by-step guide to using the Face-Type gaze typing system.

## 🎬 Getting Started

### Installation (One-Time Setup)

**Option 1: Quick Install**
```bash
./run.sh
```
This will automatically install dependencies and launch the app.

**Option 2: Manual Install**
```bash
pip install -r requirements.txt
python main.py
```

**Option 3: Setup Script**
```bash
./setup.sh  # Interactive setup with virtual environment option
```

## 📖 First Time Using Face-Type

### Step 1: Position Yourself

```
        💡 Lighting Source (in front)
              ↓
         
    🪟 ═══════════════ 🪟
         
         [  📹  ]  ← Webcam
         
          (👤)     ← You
         
      50-70cm distance
```

**Checklist:**
- ✅ Sit 50-70cm from your webcam
- ✅ Face the camera directly
- ✅ Ensure good front lighting
- ✅ Keep your full face visible
- ✅ Minimize backlighting

### Step 2: Launch Application

```bash
python main.py
```

You'll see:
```
====================================================
Face-Type: Gaze Typing System
====================================================

Instructions:
- Look at a key for 1.5 seconds to type it
- The key will change color as you gaze at it
- Use SPACE, BACKSPACE, and CLEAR for special functions

Controls:
- Press 'c' to toggle camera view
- Press 'q' or ESC to quit
====================================================

Starting application...
```

### Step 3: Understanding the Interface

When the application starts, you'll see:

```
┌─────────────────────────────────────────────────────┐
│ Text Area: Your typing appears here_                │
│                                   ┌─────────┐       │
│                                   │ Camera  │       │
│                                   │  Feed   │       │
│                                   └─────────┘       │
├─────────────────────────────────────────────────────┤
│ Look at a key for 1.5 seconds to type              │
├─────────────────────────────────────────────────────┤
│  1   2   3   4   5   6   7   8   9   0             │
│  Q   W   E   R   T   Y   U   I   O   P             │
│  A   S   D   F   G   H   J   K   L   ;      ⊕      │
│  Z   X   C   V   B   N   M   ,   .   ?             │
│       SPACE      BACKSPACE      CLEAR               │
└─────────────────────────────────────────────────────┘
```

**Interface Elements:**
- 📝 **Text Area**: Shows what you've typed
- 📹 **Camera Feed**: Your webcam view (toggle with 'c')
- ⌨️ **Virtual Keyboard**: Keys you can type
- ⊕ **Gaze Cursor**: Yellow crosshair showing where you're looking

## 🎯 How to Type

### The Gaze-to-Type Process

1. **Look** at the letter you want to type
2. **Hold** your gaze steady on that key
3. **Watch** the key change color from gray → yellow → green
4. **Wait** for 1.5 seconds
5. **Done** - the key activates automatically!

### Visual Feedback Timeline

```
Time: 0s          0.5s          1.0s          1.5s
      │            │             │             │
Key:  ░░░░  →  ▒▒▒▒  →  ▓▓▓▓  →  ████  → 💥 TYPED!
     Gray    Yellow    Lt Green  Dk Green  Activated

Gaze: ⊕ Fixed on key center
```

### Color Guide

| Color | Meaning |
|-------|---------|
| Gray (░░░░) | Not selected |
| Yellow-Green (▒▒▒▒) | Gazing started (0-0.5s) |
| Light Green (▓▓▓▓) | Halfway there (0.5-1.0s) |
| Dark Green (████) | Almost ready (1.0-1.5s) |
| **Flash** | Key activated! |

## ⌨️ Special Keys

### SPACE
- Use to add a space between words
- Look at "SPACE" button for 1.5s

### BACKSPACE
- Delete the last character
- Look at "BACKSPACE" button for 1.5s

### CLEAR
- Delete all typed text
- Look at "CLEAR" button for 1.5s

## 💡 Tips for Success

### 1. Calibrating Your Gaze

When you first start:
- Try looking at the corners of the screen
- Observe where the yellow gaze cursor appears
- Adjust your head position if needed
- The system works best when you're centered

### 2. Maintaining Accuracy

**DO:**
- ✅ Keep your head relatively still
- ✅ Look at the center of keys
- ✅ Hold your gaze completely steady
- ✅ Blink normally (won't interrupt tracking)

**DON'T:**
- ❌ Move your head while gazing
- ❌ Look away before the timer completes
- ❌ Rush - let the full 1.5s elapse
- ❌ Strain your eyes - take breaks!

### 3. Typing Speed

**Beginner:** 5-10 WPM (words per minute)
- Focus on accuracy first
- Get comfortable with the gaze cursor
- Learn the keyboard layout

**Intermediate:** 10-15 WPM
- Develop muscle memory (eye memory!)
- Start planning your next letter
- Reduce head movement

**Advanced:** 15-20+ WPM
- Smooth eye transitions
- Anticipate key positions
- Efficient gaze patterns

### 4. Optimal Lighting

```
GOOD ✅                    BAD ❌
    💡                        
     ↓                     💡 Window
  [ 📹 ]                    ↓
   (👤)                  [ 📹 ]
                          (👤👻)  ← Backlit
                          
Front lit                Backlit/shadow
Clear face               Dark face
```

## 🔧 Customization

### Adjusting Dwell Time

If 1.5 seconds is too slow/fast, edit `config.py`:

```python
DWELL_TIME = 1.0  # Faster (less precise)
DWELL_TIME = 2.0  # Slower (more precise)
```

### Changing Keyboard Layout

In `config.py`, uncomment alternative layouts:

```python
# QWERTY (default)
KEYBOARD_LAYOUT = [
    ['1', '2', '3', ...],
    ['Q', 'W', 'E', ...],
    ...
]

# Or use DVORAK
# KEYBOARD_LAYOUT = DVORAK_LAYOUT
```

### Display Size

```python
WINDOW_WIDTH = 1200   # Make wider
WINDOW_HEIGHT = 800   # Make taller
```

## 🎮 Keyboard Controls

| Key | Action | When to Use |
|-----|--------|-------------|
| `c` | Toggle camera | Hide/show camera feed to reduce distraction |
| `q` | Quit | Exit application |
| `ESC` | Quit | Alternative exit method |

## 🐛 Troubleshooting

### "No face detected"

**Problem:** Camera can't see your face
**Solutions:**
1. Move closer to camera (50-70cm)
2. Improve lighting - add front light
3. Center your face in the frame
4. Remove any face obstructions

### Gaze cursor jumping around

**Problem:** Unstable eye tracking
**Solutions:**
1. Stabilize your head
2. Improve lighting on your face
3. Ensure eyes are clearly visible
4. Try adjusting `SMOOTHING_FACTOR` in config.py

### Keys not activating

**Problem:** Looking at keys but they won't type
**Solutions:**
1. Look directly at center of key (not edge)
2. Hold gaze completely still for full 1.5s
3. Check gaze cursor is actually on the key
4. Verify key is turning green (if not, tracking issue)

### Poor accuracy

**Problem:** Gaze cursor doesn't match where you're looking
**Solutions:**
1. Adjust distance from camera
2. Center yourself in frame
3. Improve lighting conditions
4. Clean camera lens
5. Try different head position/angle

### Camera won't open

**Problem:** "Could not open camera" error
**Solutions:**
1. Close other apps using webcam (Zoom, Skype, etc.)
2. Check camera permissions
3. Try different camera index in config.py:
   ```python
   CAMERA_INDEX = 1  # Try 1 instead of 0
   ```
4. Restart computer

## 📊 Practice Exercises

### Exercise 1: Accuracy Training
Type the alphabet:
```
ABCDEFGHIJKLMNOPQRSTUVWXYZ
```
Goal: 100% accuracy, speed doesn't matter

### Exercise 2: Speed Training
Type common words:
```
THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG
```
Goal: Smooth transitions between keys

### Exercise 3: Special Keys
Practice using special keys:
```
HELLO WORLD [BACKSPACE] [BACKSPACE] [BACKSPACE] [BACKSPACE] [BACKSPACE] THERE
```

### Exercise 4: Real Typing
Type a sentence you'd actually use:
```
I AM LEARNING TO TYPE WITH MY EYES
```

## 🎯 Best Practices

### Before Each Session
1. Ensure good lighting
2. Position yourself comfortably
3. Close unnecessary applications
4. Take a moment to relax your eyes

### During Typing
1. Maintain steady head position
2. Blink normally
3. Take breaks every 5-10 minutes
4. Stay relaxed

### After Sessions
1. Rest your eyes
2. Look at distant objects
3. Avoid eye strain

## 🏆 Mastery Checklist

- [ ] Successfully typed your name
- [ ] Achieved 10 WPM typing speed
- [ ] Typed a full sentence without errors
- [ ] Used all special keys (SPACE, BACKSPACE, CLEAR)
- [ ] Customized dwell time to your preference
- [ ] Typed continuously for 5 minutes
- [ ] Achieved 15 WPM
- [ ] Typed 100 characters without looking at keyboard
- [ ] Achieved 20 WPM
- [ ] Teaching someone else to use Face-Type!

## 📞 Getting Help

1. **Read documentation:**
   - README.md - Full documentation
   - QUICKSTART.md - Quick setup
   - ARCHITECTURE.md - Technical details

2. **Test components:**
   ```bash
   python test_camera.py  # Test camera
   ```

3. **Check configuration:**
   - Review `config.py` settings
   - Try default settings first

4. **Debug mode:**
   Enable in `config.py`:
   ```python
   DEBUG_MODE = True
   ```

## 🎓 Advanced Usage

### Recording Sessions
```bash
# Add this to main.py to record
# fourcc = cv2.VideoWriter_fourcc(*'XVID')
# out = cv2.VideoWriter('session.avi', fourcc, 20.0, (1200, 800))
```

### Custom Layouts
Create your own keyboard layout in `config.py`

### Integration
Use Face-Type output in your own applications

## 🌟 Success Stories

**Tips from experienced users:**

> "Start slow! Don't rush the 1.5 seconds. Accuracy first, speed will come naturally." - Alex

> "I found that slightly dimming the room lights and using a desk lamp works best." - Sam

> "Practice typing your name 10 times. By the end, you'll be much more comfortable!" - Jordan

---

**Ready to start typing with your eyes?**

```bash
python main.py
```

**Happy Gazing! 👀⌨️✨**

