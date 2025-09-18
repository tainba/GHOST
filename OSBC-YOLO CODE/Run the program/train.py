
 
from ultralytics import YOLO

model = YOLO("ultralytics/cfg/models/11/OSBC-YOLO.yaml")  # build a new model from scratch

 
# Train the model
results = model.train(data="Tassel.yaml", epochs=3000, imgsz=640)


#Fill in according to the py content to run
#Ultralytics/cfg/default.yaml allows for more detailed adjustments to the hyperparameters of the model