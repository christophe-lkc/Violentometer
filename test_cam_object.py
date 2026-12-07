import cv2
from picamera2 import Picamera2
from ultralytics import YOLO

# 1. Initialize the Pi Camera
picam2 = Picamera2()
config = picam2.create_preview_configuration(main={"format": "RGB888", "size": (640, 480)})
picam2.configure(config)
picam2.start()

# 2. Load the standard object detection model
model = YOLO("yolo11n.pt")

try:
    while True:
        frame = picam2.capture_array()
        
        # 3. Use .track() instead of model() for object tracking with IDs
        # persist=True keeps IDs consistent across frames
        results = model.track(frame, imgsz=320, persist=True, tracker="bytetrack.yaml", verbose=False)
        
        # Draw bounding boxes, class names, and tracking IDs onto the frame
        annotated_frame = results[0].plot()
        
        cv2.imshow("Pi 5 Object Tracking with IDs", annotated_frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    picam2.stop()
    cv2.destroyAllWindows()
