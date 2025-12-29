Face Recognition System

A simple Face Recognition project in Python that captures facial images, trains a recognition model, and performs real‑time face recognition using those trained faces.

📌 Overview

This repository implements a basic face recognition pipeline:

Capture faces from webcam and save them.

Train a face recognition model from captured images.

Recognize faces in real‑time using the trained model.

Provides a main app interface to run the system.

🚀 Features

✔ Capture and store faces for different people
✔ Train a recognition model for your dataset
✔ Real‑time face recognition via webcam
✔ Simple file layout and modular Python scripts

🗂 Repository Structure
dataset/                # Folder to store captured face images
capture_faces.py        # Capture faces from webcam
train_model.py          # Train face recognition model
recognize_faces.py      # Demo real‑time recognition
main.py                 # Main application entry point
names.json              # JSON file mapping face IDs to names
trainer.yml             # Trained model data

🛠 Prerequisites

Make sure you have the following installed:

Python 3.7+

OpenCV (opencv-python)

face_recognition library (or compatible face detection/recognition library)

NumPy

Install required dependencies:

pip install -r requirements.txt


Note: If your project doesn’t include requirements.txt, create one with dependencies like:

opencv-python
face_recognition
numpy

📸 Step 1: Capture Faces

Use the webcam to capture face images for each person:

python capture_faces.py


Follow the prompts to enter a name or ID, and move in front of the camera. A set number of face images will be saved in dataset/.

🧠 Step 2: Train the Model

Once you have captured faces, train your face recognition model:

python train_model.py


This will generate a trainer.yml file used for recognizing faces later.

🔍 Step 3: Recognize Faces

Run real‑time face recognition using:

python recognize_faces.py


A live webcam window will open. The system will show recognized names and “Unknown” for unregistered faces.

▶ Main Script

Alternatively, you can start everything from:

python main.py


Customize this script to control app workflow.

📘 How It Works

Face Capture: Frames are read from a webcam, faces are detected, and cropped images are saved.

Training: The training script reads saved face images and trains a face classifier.

Recognition: A real‑time camera feed is processed, matching faces against the trained model.

🧩 Customization

Feel free to:

Change face detection thresholds

Integrate a better model (e.g., FaceNet/Dlib)

Save attendance logs or timestamps

💡 Tips

Ensure lighting is good when capturing face photos.

Capture multiple angles for better recognition.

Increase dataset size for improved accuracy.
