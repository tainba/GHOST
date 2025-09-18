OSBC-YOLO User Guide

This document aims to provide a comprehensive guide on how to use the OSBC-YOLO model.Users need to configure a Python environment and install the necessary dependencies according to the requirements.txt file.This guide will walk you through the entire process step by step.
#############
Step 1: Folder Content Introduction
The code presented in this paper is primarily utilized and implemented within the following three directories: ultralytics, Datasets, Run_the_program.Below are introductions to three folders：

1.ultralytics:The contents of the ultralytics directory constitute the core of the entire project, encompassing all source code, configuration files, utility scripts, and model definitions necessary for implementing object detection tasks.

2.Datasets：The Datasets directory stores all dataset-related files, including raw images, annotation files, as well as scripts for dataset partitioning and preprocessing.

3.Run the progarm:The "Run the program" folder serves as the location for training models, validating models, running detection on data, and generating model heatmaps.
#############
Part 2: Model Application
First, the processed dataset needs to be placed into the Datasets directory, with the specific structure detailed below:
Directory structure example:
dataset/
├── train/
│ ├── images/
│ │ ├── image1.jpg
│ │ └── image2.jpg
│ └── labels/
│ ├── image1.txt
│ └── image2.txt
└── val/
├── images/
│ ├── image3.jpg
│ └── image4.jpg
└── labels/
├── image3.txt
└── image4.txt
Next, navigate to the "Run the program" folder and open the corresponding Python file based on your dataset and task requirements. Taking detect.py as an example: after opening the file, specify the model path in model = YOLO('insert_model_path_here') and configure the image path in results = model('Sample_image.JPG', save=True, visualize=False). Finally, execute the script to run the detection process.