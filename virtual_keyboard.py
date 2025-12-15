"""
Virtual keyboard with gaze-based interaction
Displays a keyboard layout and detects when user is gazing at keys
"""
import cv2
import numpy as np
import time


class VirtualKeyboard:
    def __init__(self, width=1200, height=800):
        self.width = width
        self.height = height
        self.keyboard_height = 400
        
        # Keyboard layout (QWERTY)
        self.keys = [
            ['1', '2', '3', '4', '5', '6', '7', '8', '9', '0'],
            ['Q', 'W', 'E', 'R', 'T', 'Y', 'U', 'I', 'O', 'P'],
            ['A', 'S', 'D', 'F', 'G', 'H', 'J', 'K', 'L', ';'],
            ['Z', 'X', 'C', 'V', 'B', 'N', 'M', ',', '.', '?'],
            ['SPACE', 'BACKSPACE', 'CLEAR']
        ]
        
        self.key_rects = {}
        self.current_key = None
        self.gaze_start_time = None
        self.dwell_time = 1.5  # seconds to trigger key press
        
        # Text output
        self.typed_text = ""
        
        self._calculate_key_positions()
        
    def _calculate_key_positions(self):
        """Calculate the rectangular boundaries for each key"""
        y_start = self.height - self.keyboard_height + 20
        row_height = (self.keyboard_height - 40) // len(self.keys)
        
        for row_idx, row in enumerate(self.keys):
            y = y_start + row_idx * row_height
            
            if row_idx < 4:  # Regular rows
                key_width = (self.width - 40) // len(row)
                for col_idx, key in enumerate(row):
                    x = 20 + col_idx * key_width
                    self.key_rects[key] = (x, y, key_width - 5, row_height - 5)
            else:  # Special keys row
                key_width = (self.width - 40) // 3
                for col_idx, key in enumerate(row):
                    x = 20 + col_idx * key_width
                    self.key_rects[key] = (x, y, key_width - 5, row_height - 5)
    
    def get_key_at_position(self, gaze_x, gaze_y):
        """
        Check which key is being looked at
        gaze_x, gaze_y: normalized coordinates (0-1)
        Returns: key character or None
        """
        # Convert normalized coordinates to screen coordinates
        screen_x = int(gaze_x * self.width)
        screen_y = int(gaze_y * self.height)
        
        for key, (x, y, w, h) in self.key_rects.items():
            if x <= screen_x <= x + w and y <= screen_y <= y + h:
                return key
        
        return None
    
    def update_gaze(self, gaze_pos):
        """
        Update gaze position and check for dwell-time key activation
        Returns: activated key or None
        """
        if gaze_pos is None:
            self.current_key = None
            self.gaze_start_time = None
            return None
        
        key = self.get_key_at_position(gaze_pos[0], gaze_pos[1])
        
        # Check if we're looking at a new key
        if key != self.current_key:
            self.current_key = key
            self.gaze_start_time = time.time() if key else None
            return None
        
        # Check if we've been looking at the same key long enough
        if key and self.gaze_start_time:
            elapsed = time.time() - self.gaze_start_time
            if elapsed >= self.dwell_time:
                self.gaze_start_time = time.time()  # Reset timer
                return self._handle_key_press(key)
        
        return None
    
    def _handle_key_press(self, key):
        """Process a key press"""
        if key == 'SPACE':
            self.typed_text += ' '
        elif key == 'BACKSPACE':
            self.typed_text = self.typed_text[:-1]
        elif key == 'CLEAR':
            self.typed_text = ''
        else:
            self.typed_text += key
        
        return key
    
    def get_dwell_progress(self):
        """Get current dwell progress (0-1) for the current key"""
        if self.current_key and self.gaze_start_time:
            elapsed = time.time() - self.gaze_start_time
            return min(elapsed / self.dwell_time, 1.0)
        return 0
    
    def draw(self, frame, gaze_pos=None):
        """Draw the virtual keyboard on the frame"""
        # Create keyboard area background
        keyboard_y = self.height - self.keyboard_height
        cv2.rectangle(frame, (0, keyboard_y), (self.width, self.height), 
                     (40, 40, 40), -1)
        
        # Draw text display area
        cv2.rectangle(frame, (0, 0), (self.width, keyboard_y), (30, 30, 30), -1)
        
        # Draw typed text
        text_y = keyboard_y // 2
        font_scale = 1.2
        thickness = 2
        
        # Word wrap the text
        display_text = self.typed_text
        max_width = self.width - 40
        
        # Simple text display (you could add word wrapping here)
        if len(display_text) > 60:
            display_text = "..." + display_text[-57:]
        
        cv2.putText(frame, display_text, (20, text_y), 
                   cv2.FONT_HERSHEY_SIMPLEX, font_scale, (255, 255, 255), thickness)
        
        # Draw cursor
        text_size = cv2.getTextSize(display_text, cv2.FONT_HERSHEY_SIMPLEX, 
                                   font_scale, thickness)[0]
        cursor_x = 20 + text_size[0] + 5
        if int(time.time() * 2) % 2 == 0:  # Blinking cursor
            cv2.line(frame, (cursor_x, text_y - 20), (cursor_x, text_y + 5), 
                    (255, 255, 255), 2)
        
        # Draw keys
        for key, (x, y, w, h) in self.key_rects.items():
            # Determine key color
            if key == self.current_key:
                progress = self.get_dwell_progress()
                # Interpolate color based on dwell progress
                color_intensity = int(255 * progress)
                color = (color_intensity, 255 - color_intensity, 100)
            else:
                color = (80, 80, 80)
            
            # Draw key background
            cv2.rectangle(frame, (x, y), (x + w, y + h), color, -1)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (200, 200, 200), 2)
            
            # Draw key label
            font_scale = 0.5 if len(key) > 1 else 0.8
            text_size = cv2.getTextSize(key, cv2.FONT_HERSHEY_SIMPLEX, 
                                       font_scale, 2)[0]
            text_x = x + (w - text_size[0]) // 2
            text_y = y + (h + text_size[1]) // 2
            cv2.putText(frame, key, (text_x, text_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, font_scale, (255, 255, 255), 2)
        
        # Draw gaze point
        if gaze_pos:
            gaze_x = int(gaze_pos[0] * self.width)
            gaze_y = int(gaze_pos[1] * self.height)
            cv2.circle(frame, (gaze_x, gaze_y), 15, (0, 255, 255), 2)
            cv2.circle(frame, (gaze_x, gaze_y), 3, (0, 255, 255), -1)
        
        # Draw instructions
        cv2.putText(frame, "Look at a key for 1.5 seconds to type", 
                   (20, keyboard_y - 20), cv2.FONT_HERSHEY_SIMPLEX, 
                   0.6, (200, 200, 200), 1)
        
        return frame

