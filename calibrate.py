#!/usr/bin/env python3
"""
Interactive calibration tool for Face-Type eye tracking
Helps you find the best gain and offset values for accurate gaze tracking
"""
import cv2
import numpy as np
from eye_tracker import EyeTracker


class CalibrationTool:
    def __init__(self):
        self.window_name = "Face-Type Calibration"
        self.camera = None
        self.eye_tracker = EyeTracker()
        self.width = 1200
        self.height = 800
        
        # Calibration points (9-point grid)
        self.calibration_points = [
            (0.1, 0.1), (0.5, 0.1), (0.9, 0.1),  # Top row
            (0.1, 0.5), (0.5, 0.5), (0.9, 0.5),  # Middle row
            (0.1, 0.9), (0.5, 0.9), (0.9, 0.9),  # Bottom row
        ]
        self.current_point_idx = 0
        
    def initialize_camera(self):
        """Initialize the webcam"""
        self.camera = cv2.VideoCapture(0)
        if not self.camera.isOpened():
            print("Error: Could not open camera")
            return False
        
        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        return True
    
    def run(self):
        """Run the calibration tool"""
        if not self.initialize_camera():
            return
        
        print("=" * 60)
        print("Face-Type Calibration Tool")
        print("=" * 60)
        print("\nInstructions:")
        print("1. Look at the GREEN target circles")
        print("2. Your gaze cursor (YELLOW) should align with the target")
        print("3. Press SPACE to cycle through calibration points")
        print("4. Observe if cursor is too far left/right/up/down")
        print("\nAdjust in config.py:")
        print("- Cursor doesn't reach edges? Increase GAZE_GAIN")
        print("- Cursor always offset? Adjust GAZE_OFFSET")
        print("\nControls:")
        print("- SPACE: Next calibration point")
        print("- 'r': Reset to first point")
        print("- 'q' or ESC: Quit")
        print("=" * 60)
        print("\nCurrent settings:")
        print(f"  GAZE_GAIN_X: {self.eye_tracker.gain_x}")
        print(f"  GAZE_GAIN_Y: {self.eye_tracker.gain_y}")
        print(f"  GAZE_OFFSET_X: {self.eye_tracker.offset_x}")
        print(f"  GAZE_OFFSET_Y: {self.eye_tracker.offset_y}")
        print(f"  SMOOTHING_FACTOR: {self.eye_tracker.smoothing_factor}")
        print("=" * 60)
        print("\nStarting calibration...\n")
        
        try:
            while True:
                ret, frame = self.camera.read()
                if not ret:
                    break
                
                frame = cv2.flip(frame, 1)
                gaze_pos = self.eye_tracker.get_eye_position(frame)
                
                # Create display
                display = self._create_display(gaze_pos)
                
                cv2.imshow(self.window_name, display)
                
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q') or key == 27:  # 'q' or ESC
                    break
                elif key == ord(' '):  # SPACE
                    self.current_point_idx = (self.current_point_idx + 1) % len(self.calibration_points)
                    print(f"Calibration point {self.current_point_idx + 1}/{len(self.calibration_points)}")
                elif key == ord('r'):  # Reset
                    self.current_point_idx = 0
                    print("Reset to first calibration point")
                
        except KeyboardInterrupt:
            print("\nCalibration interrupted")
        finally:
            self.cleanup()
    
    def _create_display(self, gaze_pos):
        """Create calibration display"""
        display = np.zeros((self.height, self.width, 3), dtype=np.uint8)
        display[:] = (30, 30, 30)  # Dark background
        
        # Get current calibration point
        target_x, target_y = self.calibration_points[self.current_point_idx]
        target_px_x = int(target_x * self.width)
        target_px_y = int(target_y * self.height)
        
        # Draw all calibration points (small)
        for i, (px, py) in enumerate(self.calibration_points):
            x = int(px * self.width)
            y = int(py * self.height)
            color = (100, 100, 100) if i != self.current_point_idx else (0, 255, 0)
            thickness = 1 if i != self.current_point_idx else 3
            cv2.circle(display, (x, y), 10, color, thickness)
        
        # Draw current target (large green circle)
        cv2.circle(display, (target_px_x, target_px_y), 50, (0, 255, 0), 3)
        cv2.circle(display, (target_px_x, target_px_y), 5, (0, 255, 0), -1)
        
        # Draw target label
        label = f"Look here ({self.current_point_idx + 1}/{len(self.calibration_points)})"
        cv2.putText(display, label, (target_px_x - 80, target_px_y - 70),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Draw gaze cursor (yellow crosshair)
        if gaze_pos:
            gaze_x = int(gaze_pos[0] * self.width)
            gaze_y = int(gaze_pos[1] * self.height)
            
            # Crosshair
            cv2.line(display, (gaze_x - 20, gaze_y), (gaze_x + 20, gaze_y), (0, 255, 255), 2)
            cv2.line(display, (gaze_x, gaze_y - 20), (gaze_x, gaze_y + 20), (0, 255, 255), 2)
            cv2.circle(display, (gaze_x, gaze_y), 15, (0, 255, 255), 2)
            
            # Calculate offset from target
            offset_x = gaze_x - target_px_x
            offset_y = gaze_y - target_px_y
            distance = np.sqrt(offset_x**2 + offset_y**2)
            
            # Show accuracy info
            accuracy_text = f"Offset: X={offset_x:+4d}px, Y={offset_y:+4d}px, Dist={distance:.0f}px"
            cv2.putText(display, accuracy_text, (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            # Draw line from gaze to target
            cv2.line(display, (gaze_x, gaze_y), (target_px_x, target_px_y), (255, 0, 255), 1)
        else:
            cv2.putText(display, "No face detected", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        # Instructions
        cv2.putText(display, "SPACE=Next | R=Reset | Q=Quit", 
                   (10, self.height - 20),
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (200, 200, 200), 1)
        
        # Current settings
        settings_text = [
            f"Gain: X={self.eye_tracker.gain_x:.1f}, Y={self.eye_tracker.gain_y:.1f}",
            f"Offset: X={self.eye_tracker.offset_x:.2f}, Y={self.eye_tracker.offset_y:.2f}",
        ]
        y_pos = self.height - 80
        for text in settings_text:
            cv2.putText(display, text, (10, y_pos),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (150, 150, 150), 1)
            y_pos += 25
        
        return display
    
    def cleanup(self):
        """Release resources"""
        if self.camera:
            self.camera.release()
        self.eye_tracker.release()
        cv2.destroyAllWindows()
        
        print("\n" + "=" * 60)
        print("Calibration Tips:")
        print("=" * 60)
        
        print("\nIf your gaze cursor was consistently...")
        print("\n1. NOT reaching the edges:")
        print("   → INCREASE gain in config.py:")
        print("   GAZE_GAIN_X = 1.8  # or 2.0")
        print("   GAZE_GAIN_Y = 1.8  # or 2.0")
        
        print("\n2. OVERSHOOTING past edges:")
        print("   → DECREASE gain in config.py:")
        print("   GAZE_GAIN_X = 1.2  # or 1.0")
        print("   GAZE_GAIN_Y = 1.2  # or 1.0")
        
        print("\n3. Always TOO FAR LEFT:")
        print("   → INCREASE offset_x in config.py:")
        print("   GAZE_OFFSET_X = 0.1  # or 0.15")
        
        print("\n4. Always TOO FAR RIGHT:")
        print("   → DECREASE offset_x in config.py:")
        print("   GAZE_OFFSET_X = -0.1  # or -0.15")
        
        print("\n5. Always TOO FAR UP:")
        print("   → INCREASE offset_y in config.py:")
        print("   GAZE_OFFSET_Y = 0.1  # or 0.15")
        
        print("\n6. Always TOO FAR DOWN:")
        print("   → DECREASE offset_y in config.py:")
        print("   GAZE_OFFSET_Y = -0.1  # or -0.15")
        
        print("\nAfter adjusting config.py, run calibration again!")
        print("=" * 60)


if __name__ == "__main__":
    tool = CalibrationTool()
    tool.run()

