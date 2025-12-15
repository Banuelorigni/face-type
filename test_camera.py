#!/usr/bin/env python3
"""
Simple camera test script to verify your webcam is working
"""
import cv2
import sys


def test_camera():
    print("Testing camera access...")
    print("Press 'q' to quit")
    print("-" * 40)
    
    # Try to open the camera
    camera = cv2.VideoCapture(0)
    
    if not camera.isOpened():
        print("ERROR: Could not open camera!")
        print("Troubleshooting:")
        print("1. Check if another app is using the webcam")
        print("2. Verify camera permissions")
        print("3. Try a different camera index (edit this file, change '0' to '1')")
        return False
    
    print("Camera opened successfully!")
    print(f"Resolution: {int(camera.get(cv2.CAP_PROP_FRAME_WIDTH))}x{int(camera.get(cv2.CAP_PROP_FRAME_HEIGHT))}")
    print(f"FPS: {camera.get(cv2.CAP_PROP_FPS)}")
    print("-" * 40)
    
    frame_count = 0
    
    try:
        while True:
            ret, frame = camera.read()
            
            if not ret:
                print("Failed to capture frame")
                break
            
            frame_count += 1
            
            # Display frame info
            cv2.putText(frame, f"Frame: {frame_count}", (10, 30),
                       cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2.putText(frame, "Camera is working! Press 'q' to quit", (10, 70),
                       cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
            
            cv2.imshow("Camera Test", frame)
            
            # Exit on 'q' key
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
                
    except KeyboardInterrupt:
        print("\nTest interrupted by user")
    finally:
        camera.release()
        cv2.destroyAllWindows()
        print(f"\nCaptured {frame_count} frames")
        print("Camera test completed!")
    
    return True


if __name__ == "__main__":
    success = test_camera()
    sys.exit(0 if success else 1)

