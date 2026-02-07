python -m venv yolo_env
yolo_env\Scripts\activate
pip install --upgrade pip
pip install ultralytics opencv-python numpy torch torchvision
(Verify installs-
python -c "import cv2; print(cv2.__version__)"
python -c "from ultralytics import YOLO; print('YOLO OK')"
)
yolov8s.pt
