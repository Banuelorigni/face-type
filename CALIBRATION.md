# Eye Tracking Calibration Guide

## Overview

The eye tracking system now:
1. ✅ Tracks **eye movement** (not head movement)
2. ✅ Uses **calibration parameters** for accuracy
3. ✅ Provides an **interactive calibration tool**

## Quick Calibration (Recommended)

Run the interactive calibration tool:
```bash
python calibrate.py
```

This will:
- Show you 9 calibration points around the screen
- Display your gaze cursor position vs. target
- Tell you exactly what to adjust in `config.py`

## What Changed

The eye tracking has been updated to track **eye movement** instead of **head movement**. The system now calculates where your iris is positioned *relative to your eye socket*, not relative to the screen.

Additionally, **gain and offset parameters** allow you to calibrate accuracy.

## Testing the Fix

### Test 1: Head Movement Test
1. Run the application: `python main.py`
2. **Keep your eyes looking at the center** of the screen
3. Move your head left and right
4. **Expected**: The gaze cursor should stay roughly in the same place
5. ✅ If it stays centered = working correctly!
6. ❌ If it moves with your head = still has the old problem

### Test 2: Eye Movement Test
1. **Keep your head still**
2. Look left with just your eyes
3. **Expected**: Cursor moves left
4. Look right with just your eyes
5. **Expected**: Cursor moves right
6. Look up/down with just your eyes
7. **Expected**: Cursor moves up/down

## Calibration Parameters

Edit `config.py` to adjust these values:

### 1. Gain (Sensitivity)
```python
GAZE_GAIN_X = 1.5  # Horizontal sensitivity
GAZE_GAIN_Y = 1.5  # Vertical sensitivity
```
- **Cursor doesn't reach edges?** Increase to 1.8 or 2.0
- **Cursor overshoots?** Decrease to 1.2 or 1.0
- **Good starting range:** 1.3 - 1.8

### 2. Offset (Alignment)
```python
GAZE_OFFSET_X = 0.0  # Horizontal offset
GAZE_OFFSET_Y = 0.0  # Vertical offset
```
- **Cursor always left of target?** Increase (try 0.1 or 0.15)
- **Cursor always right of target?** Decrease (try -0.1 or -0.15)
- **Same for Y axis** (up = increase, down = decrease)
- **Typical range:** -0.2 to 0.2

### 3. Smoothing
```python
SMOOTHING_FACTOR = 0.4  # How smooth vs. responsive
```
- **Too jittery?** Increase to 0.5 or 0.6
- **Too laggy?** Decrease to 0.3 or 0.2
- **Recommended range:** 0.3 - 0.5

## Step-by-Step Calibration

### Step 1: Run Calibration Tool
```bash
python calibrate.py
```

### Step 2: Check Each Point
- Look at each green target circle
- Your yellow cursor should align with it
- Press SPACE to move to next point
- Note the pixel offset displayed

### Step 3: Identify Issues

**Problem: Cursor always 100-200px short of edges**
```python
# In config.py, increase gain:
GAZE_GAIN_X = 1.8  # Increase from 1.5
GAZE_GAIN_Y = 1.8
```

**Problem: Cursor consistently offset in one direction**
```python
# Cursor always left? Increase offset:
GAZE_OFFSET_X = 0.1  # Shift cursor right

# Cursor always up? Decrease offset:
GAZE_OFFSET_Y = -0.1  # Shift cursor down
```

**Problem: Jumpy/jittery**
```python
SMOOTHING_FACTOR = 0.5  # Increase smoothing
```

### Step 4: Test Again
1. Save `config.py`
2. Run `python calibrate.py` again
3. Check if accuracy improved
4. Repeat until satisfied

## Calibration Tips

### If tracking is inaccurate
1. **Run calibration tool first**: `python calibrate.py`
2. **Improve lighting**: Make sure your face is well-lit from the front
3. **Check distance**: Sit 50-70cm from the camera
4. **Center yourself**: Keep your face centered in the camera view
5. **Clean lens**: Make sure your camera lens is clean
6. **Eye visibility**: Ensure both eyes are clearly visible

## How It Works Now

### Before (Old Method)
```
Iris Position on Screen → Direct Mapping
Problem: Head movement changes iris screen position
```

### After (New Method)
```
Iris Position in Eye Socket → Ratio Calculation → Mapping
Solution: Head can move, only eye movement matters
```

### Technical Details

The system now:
1. Detects eye corner landmarks (inner, outer, top, bottom)
2. Calculates iris position as a ratio within the eye boundaries
3. Uses this ratio (0-1) for each eye
4. Averages both eyes for stability
5. Applies exponential smoothing to reduce jitter

## Common Calibration Scenarios

### Scenario 1: Perfect Tracking
- Cursor follows eye movement smoothly
- Head movement doesn't affect cursor much
- Can reach all keyboard keys
- **Action**: No changes needed! 🎉

### Scenario 2: Too Sensitive
- Cursor jumps around
- Hard to hold on one key
- **Solution**: Increase `SMOOTHING_FACTOR` to 0.5-0.6

### Scenario 3: Too Slow
- Cursor lags behind eye movement
- Feels sluggish
- **Solution**: Decrease `SMOOTHING_FACTOR` to 0.2-0.3

### Scenario 4: Limited Range
- Can't reach corners of keyboard
- Cursor doesn't move far enough
- **Solution**: 
  - Position face more centered
  - Move slightly farther from camera
  - Look more extremely toward edges

### Scenario 5: Still Head-Tracking
- Cursor still moves with head
- **Solution**: 
  - Restart the application to load new code
  - Make sure you're running the updated version
  - Check that numpy is installed: `pip install numpy`

## Quick Verification

Run this test:
```
1. Look at top-left of screen, keep head still
   → Cursor should be top-left

2. Keep looking top-left, move head to the right
   → Cursor should stay roughly top-left

3. Move head back to center, look bottom-right
   → Cursor should move to bottom-right

4. Keep looking bottom-right, tilt head slightly
   → Cursor should stay roughly bottom-right
```

If cursor stays in position during head movement but moves with eye movement, **you're all set!** ✅

## Advanced Tuning

### For Very Stable Tracking
```python
# config.py
SMOOTHING_FACTOR = 0.6
MIN_TRACKING_CONFIDENCE = 0.6
```

### For Very Responsive Tracking
```python
# config.py
SMOOTHING_FACTOR = 0.2
MIN_TRACKING_CONFIDENCE = 0.4
```

### For Best Balance (Default)
```python
# config.py
SMOOTHING_FACTOR = 0.4
MIN_TRACKING_CONFIDENCE = 0.5
```

## Troubleshooting

### Problem: Cursor still moves with head
**Cause**: Old tracking method
**Fix**: Restart the application with the updated code

### Problem: No cursor visible
**Cause**: Face not detected
**Fix**: Improve lighting, move closer to camera

### Problem: Erratic movement
**Cause**: Poor face/eye detection
**Fix**: Better lighting, clean camera, check eye visibility

### Problem: Cursor stuck in one area
**Cause**: Limited eye movement range detected
**Fix**: Look more extremely, check camera angle

## Need Help?

1. Check this guide for common issues
2. Review [USAGE_GUIDE.md](USAGE_GUIDE.md) for general tips
3. Try different `SMOOTHING_FACTOR` values (0.2-0.6 range)
4. Ensure good lighting and positioning

---

**After calibration, try typing: "THE QUICK BROWN FOX"**

If you can successfully type this, your calibration is good! 🎯

