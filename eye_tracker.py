"""
Eye tracking module using MediaPipe Face Mesh
Detects facial landmarks and calculates gaze direction
"""
import cv2
import mediapipe as mp
import numpy as np


class EyeTracker:
    def __init__(self):
        self.mp_face_mesh = mp.solutions.face_mesh
        self.face_mesh = self.mp_face_mesh.FaceMesh(
            max_num_faces=1,
            refine_landmarks=True,
            min_detection_confidence=0.5,
            min_tracking_confidence=0.5
        )
        
        # Key landmark indices for eyes
        self.LEFT_EYE = [362, 385, 387, 263, 373, 380]
        self.RIGHT_EYE = [33, 160, 158, 133, 153, 144]
        self.LEFT_IRIS = [474, 475, 476, 477]
        self.RIGHT_IRIS = [469, 470, 471, 472]
        
    def get_eye_position(self, frame):
        """
        Process frame and return gaze coordinates
        Returns: (x, y) normalized coordinates (0-1 range) or None if no face detected
        """
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = self.face_mesh.process(rgb_frame)
        
        if not results.multi_face_landmarks:
            return None
            
        face_landmarks = results.multi_face_landmarks[0]
        h, w = frame.shape[:2]
        
        # Get iris positions
        left_iris_center = self._get_landmark_center(face_landmarks, self.LEFT_IRIS, w, h)
        right_iris_center = self._get_landmark_center(face_landmarks, self.RIGHT_IRIS, w, h)
        
        # Get eye boundaries
        left_eye_center = self._get_landmark_center(face_landmarks, self.LEFT_EYE, w, h)
        right_eye_center = self._get_landmark_center(face_landmarks, self.RIGHT_EYE, w, h)
        
        # Average both eyes for more stable tracking
        if left_iris_center and right_iris_center:
            avg_x = (left_iris_center[0] + right_iris_center[0]) / 2
            avg_y = (left_iris_center[1] + right_iris_center[1]) / 2
            
            # Normalize to 0-1 range (flip x because camera is mirrored)
            norm_x = 1 - (avg_x / w)
            norm_y = avg_y / h
            
            return (norm_x, norm_y)
        
        return None
    
    def _get_landmark_center(self, face_landmarks, indices, w, h):
        """Calculate center point of multiple landmarks"""
        points = []
        for idx in indices:
            landmark = face_landmarks.landmark[idx]
            points.append((landmark.x * w, landmark.y * h))
        
        if not points:
            return None
            
        center_x = sum(p[0] for p in points) / len(points)
        center_y = sum(p[1] for p in points) / len(points)
        return (center_x, center_y)
    
    def draw_debug_info(self, frame, gaze_pos):
        """Draw eye tracking debug information on frame"""
        if gaze_pos:
            x, y = gaze_pos
            h, w = frame.shape[:2]
            # Draw gaze point
            point_x = int((1 - x) * w)  # Flip back for display
            point_y = int(y * h)
            cv2.circle(frame, (point_x, point_y), 10, (0, 255, 0), -1)
            cv2.putText(frame, f"Gaze: ({x:.2f}, {y:.2f})", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        else:
            cv2.putText(frame, "No face detected", 
                       (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)
        
        return frame
    
    def release(self):
        """Release resources"""
        self.face_mesh.close()

