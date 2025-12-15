# Quick Start Guide

Get up and running with Face-Type in under 2 minutes!

## Step 1: Install Dependencies

### Option A: Automated Setup (Recommended)
```bash
chmod +x setup.sh
./setup.sh
```

### Option B: Manual Installation
```bash
pip3 install -r requirements.txt
```

## Step 2: Test Your Camera

Before running the full application, verify your camera works:

```bash
python test_camera.py
```

You should see your webcam feed. Press 'q' to exit.

## Step 3: Run Face-Type

```bash
python main.py
```

## First-Time Usage Tips

### Positioning
1. Sit 50-70cm from your webcam
2. Ensure your face is well-lit (preferably with front lighting)
3. Keep your full face visible in the frame

### Typing
1. **Look** at a key on the virtual keyboard
2. **Hold** your gaze steady for 1.5 seconds
3. **Watch** the key change color from gray → green
4. **Release** - the key will automatically type when fully green!

### Common First-Time Issues

**"No face detected"**
- Move closer to the camera
- Improve lighting
- Ensure your face is clearly visible

**Keys won't activate**
- Look directly at the center of the key
- Hold your gaze completely steady
- Wait for the full 1.5 seconds

**Gaze cursor jumping around**
- Minimize head movement
- Improve lighting conditions
- Make sure your eyes are clearly visible

## Keyboard Shortcuts

- **`c`** - Toggle camera preview on/off
- **`q`** or **`ESC`** - Quit application

## What to Expect

- Yellow crosshair = your gaze position
- Gray keys = inactive
- Green keys = you're looking at them (getting brighter as dwell time progresses)
- Camera preview in top-right corner (if enabled)

## Next Steps

Once you're comfortable with basic typing:
- Try adjusting the dwell time in `virtual_keyboard.py` (line 19)
- Experiment with different lighting conditions
- Practice to improve your accuracy and speed

## Need Help?

See the full [README.md](README.md) for detailed documentation and troubleshooting.

---

**Happy Gaze Typing! 👀⌨️**

