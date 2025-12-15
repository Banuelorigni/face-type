"""
Head/Face tracking module using MediaPipe Face Mesh
Detects facial landmarks and tracks head position for cursor control
"""
import cv2
import mediapipe as mp
import numpy as np

# Import config values with fallback defaults
try:
    from config import (
        SMOOTHING_FACTOR, 
        GAZE_GAIN_X, 
        GAZE_GAIN_Y, 
        GAZE_OFFSET_X, 
        GAZE_OFFSET_Y
    )
except ImportError:
    SMOOTHING_FACTOR = 0.3
    GAZE_GAIN_X = 1.5
    GAZE_GAIN_Y = 1.5
    GAZE_OFFSET_X = 0.0
    GAZE_OFFSET_Y = 0.0


class EyeTracker:
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # Key landmark for head tracking
        # Using nose tip (landmark 1) as the primary tracking point
        self.NOSE_TIP = 1
        
        # Initialize calibration attributes (used by calibrate.py)
        self.smoothing_factor = SMOOTHING_FACTOR
        self.gain_x = GAZE_GAIN_X
        self.gain_y = GAZE_GAIN_Y
        self.offset_x = GAZE_OFFSET_X
        self.offset_y = GAZE_OFFSET_Y
        
        # Previous gaze for smoothing
        self.prev_gaze = None
        
    def get_eye_position(self, frame):
        """
        Process frame and return head position coordinates
        Now tracks head/face position instead of eye gaze for more reliable control
        Returns: (x, y) normalized coordinates (0-1 range) or None if no face detected
        """
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        
        if not results.multi_face_landmarks:
            return None
            
        face_landmarks = results.multi_face_landmarks[0]
        h, w = frame.shape[:2]
        
        # Use nose tip as the tracking point (landmark index 1)
        # This is the most stable single point for head tracking
        nose_tip = face_landmarks.landmark[1]
        
        # Get normalized coordinates (0-1 range)
        nose_x = nose_tip.x
        nose_y = nose_tip.y
        
        # The nose position directly maps to screen position
        # When you move your head left, nose moves left in frame = cursor moves left
        # When you move your head right, nose moves right in frame = cursor moves right
        
        # Apply calibration to expand/contract the range
        # Start from center and apply gain
        head_x = (nose_x - 0.5) * self.gain_x + 0.5 + self.offset_x
        head_y = (nose_y - 0.5) * self.gain_y + 0.5 + self.offset_y
        
        # Clip to valid range
        head_x = np.clip(head_x, 0, 1)
        head_y = np.clip(head_y, 0, 1)
        
        position = (head_x, head_y)
        
        # Apply exponential smoothing for stability
        if self.prev_gaze and self.smoothing_factor > 0:
            smooth_x = self.smoothing_factor * self.prev_gaze[0] + (1 - self.smoothing_factor) * position[0]
            smooth_y = self.smoothing_factor * self.prev_gaze[1] + (1 - self.smoothing_factor) * position[1]
            position = (smooth_x, smooth_y)
        
        self.prev_gaze = position
        return position
    
    
    def draw_debug_info(self, frame, gaze_pos):
        """Draw head tracking debug information on frame"""
        if gaze_pos:
            x, y = gaze_pos
            h, w = frame.shape[:2]
            # Draw head position (coordinates are already normalized 0-1)
            point_x = int(x * w)
            point_y = int(y * h)
            cv2.circle(frame, (point_x, point_y), 10, (0, 255, 0), -1)
            cv2.putText(frame, f"Head: ({x:.2f}, {y:.2f})", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            cv2.putText(frame, "Move your head to control cursor", 
                       (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 1)
        else:
            cv2.putText(frame, "No face detected", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        return frame
    
    def release(self):
        """Release resources"""
        self.face_mesh.close()

