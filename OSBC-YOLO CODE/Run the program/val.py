
 
from ultralytics import YOLO

model = YOLO('yolo11n.pt')

 
# Train the model
results = model.val(data="coco128.yaml",  imgsz=640)


#Fill in according to the py content to run