import cv2
import os
import json

dataset_path = "dataset"
if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

# Ask for username and assign ID
username = input("Enter username: ")
names_file = "names.json"
if os.path.exists(names_file):
    with open(names_file, 'r') as f:
        names = json.load(f)
    if names:
        face_id = str(max(int(k) for k in names.keys()) + 1)
    else:
        face_id = "1"
else:
    face_id = "1"

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

cam = cv2.VideoCapture(0)

count = 0
print("Look at the camera. Press 'q' to quit.")

while True:
    ret, img = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1
        cv2.rectangle(img, (x, y), (x+w, y+h), (255, 0, 0), 2)
        cv2.imwrite(f"dataset/User.{face_id}.{count}.jpg", gray[y:y+h, x:x+w])

    cv2.imshow("Capturing Faces", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
    elif count >= 30:
        break

print("Face capture completed.")

cam.release()
cv2.destroyAllWindows()

# Save the name
names_file = "names.json"
if os.path.exists(names_file):
    with open(names_file, 'r') as f:
        names = json.load(f)
else:
    names = {}
names[face_id] = username
with open(names_file, 'w') as f:
    json.dump(names, f)
