import cv2
from picamera2 import Picamera2
from ultralytics import YOLO

# 1. Initialize the Pi Camera
picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"format": "RGB888", "size": (640, 480)})
picam2.configure(config)
picam2.start()

# 2. Load the YOLO11 pose model
model = YOLO("yolo11n-pose.pt")

try:
    while True:
        frame = picam2.capture_array()
        
        # 3. Use .track() instead of model() to get tracking IDs + Pose estimation
        # persist=True keeps IDs consistent across frames
        # tracker="bytetrack.yaml" is fast and lightweight for the Pi 5
        results = model.track(frame, imgsz=320, persist=True, tracker="bytetrack.yaml", verbose=False)
        
        # Draw skeletons, bounding boxes, and tracking IDs onto the frame
        annotated_frame = results[0].plot()
        
        cv2.imshow("Pi 5 Pose Tracking with IDs", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    picam2.stop()
    cv2.destroyAllWindows()
