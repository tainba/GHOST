
from ultralytics import YOLO
 
 
model = YOLO('Tasselyolov11n-osbc.pt')

results = model('Sample image.JPG', save=True,visualize=False)


#Fill in according to the py content to run