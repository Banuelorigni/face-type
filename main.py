#!/usr/bin/env python3
"""
Face-Type: Eye Tracking Gaze Typing Application
Uses camera to track eye movements and enable typing by gazing at keys
"""
import cv2
import sys
import numpy as np
from eye_tracker import EyeTracker
from virtual_keyboard import VirtualKeyboard


class GazeTypingApp:
    def __init__(self):
        self.window_name = "Face-Type: Gaze Typing"
        self.camera = None
        self.eye_tracker = EyeTracker()
        self.keyboard = VirtualKeyboard(width=1200, height=800)
        self.show_camera = True
        
    def initialize_camera(self):
        """Initialize the webcam"""
        self.camera = cv2.VideoCapture(0)
        if not self.camera.isOpened():
            print("Error: Could not open camera")
            return False
        
        # Set camera properties for better performance
        self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
        self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
        self.camera.set(cv2.CAP_PROP_FPS, 30)
        
        return True
    
    def run(self):
        """Main application loop"""
        if not self.initialize_camera():
            return
        
        print("=" * 60)
        print("Face-Type: Gaze Typing System")
        print("=" * 60)
        print("\nInstructions:")
        print("- Look at a key for 1.5 seconds to type it")
        print("- The key will change color as you gaze at it")
        print("- Use SPACE, BACKSPACE, and CLEAR for special functions")
        print("\nControls:")
        print("- Press 'c' to toggle camera view")
        print("- Press 'q' or ESC to quit")
        print("=" * 60)
        print("\nStarting application...\n")
        
        try:
            while True:
                ret, frame = self.camera.read()
                if not ret:
                    print("Error: Failed to capture frame")
                    break
                
                # Mirror the frame for more intuitive interaction
                frame = cv2.flip(frame, 1)
                
                # Get eye gaze position
                gaze_pos = self.eye_tracker.get_eye_position(frame)
                
                # Update keyboard with gaze position
                activated_key = self.keyboard.update_gaze(gaze_pos)
                if activated_key:
                    print(f"Key pressed: {activated_key}")
                
                # Create display frame
                display = self._create_display(frame, gaze_pos)
                
                # Show the interface
                cv2.imshow(self.window_name, display)
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q') or key == 27:  # 'q' or ESC
                    break
                elif key == ord('c'):  # Toggle camera view
                    self.show_camera = not self.show_camera
                    print(f"Camera view: {'ON' if self.show_camera else 'OFF'}")
                
        except KeyboardInterrupt:
            print("\nApplication interrupted by user")
        finally:
            self.cleanup()
    
    def _create_display(self, camera_frame, gaze_pos):
        """Create the main display combining camera feed and keyboard"""
        # Create blank canvas
        display = np.zeros((self.keyboard.height, self.keyboard.width, 3), 
                          dtype=np.uint8)
        
        # Add camera feed in the corner if enabled
        if self.show_camera:
            # Resize camera frame to fit in corner
            cam_height = 200
            cam_width = int(camera_frame.shape[1] * (cam_height / camera_frame.shape[0]))
            small_cam = cv2.resize(camera_frame, (cam_width, cam_height))
            
            # Add debug info to camera view
            small_cam = self.eye_tracker.draw_debug_info(small_cam.copy(), gaze_pos)
            
            # Place in top-right corner
            x_offset = self.keyboard.width - cam_width - 10
            y_offset = 10
            display[y_offset:y_offset+cam_height, 
                   x_offset:x_offset+cam_width] = small_cam
            
            # Add border
            cv2.rectangle(display, (x_offset-2, y_offset-2), 
                         (x_offset+cam_width+2, y_offset+cam_height+2),
                         (100, 100, 100), 2)
        
        # Draw keyboard
        display = self.keyboard.draw(display, gaze_pos)
        
        return display
    
    def cleanup(self):
        """Release resources"""
        print("\nCleaning up...")
        if self.camera:
            self.camera.release()
        self.eye_tracker.release()
        cv2.destroyAllWindows()
        print("Application closed successfully")


def main():
    """Entry point"""
    app = GazeTypingApp()
    app.run()


if __name__ == "__main__":
    main()

