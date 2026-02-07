import cv2
from ultralytics import YOLO

IP_CAM_URL = 'http://192.168.0.224:8080/video'

MODEL_PATH = 'yolov8s.pt'

model = YOLO(MODEL_PATH)

cap = cv2.VideoCapture(IP_CAM_URL)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame from IP camera.")
        break

    
    results = model(frame)

    
    annotated_frame = results[0].plot()

    
    cv2.imshow("YOLOv8 Real-Time Detection", annotated_frame)
    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
import cv2
from ultralytics import YOLO


IP_CAM_URL = 'http://192.168.0.224:8080/video'


MODEL_PATH = 'yolov8s.pt'


model = YOLO(MODEL_PATH)


cap = cv2.VideoCapture(IP_CAM_URL)

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture frame from IP camera.")
        break

    
    results = model(frame)

    
    annotated_frame = results[0].plot()

    
    cv2.imshow("YOLOv8 Real-Time Detection", annotated_frame)
    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
