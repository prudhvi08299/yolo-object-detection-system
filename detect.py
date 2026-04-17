from ultralytics import YOLO

model=YOLO("yolov8n.pt")

def detect_objects(frame):
    results=model(frame)

    for r in results:
        frame=r.plot()

    return frame