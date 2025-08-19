import cv2
import os
import numpy as np

data_dir = "my_face"
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
recognizer = cv2.face.LBPHFaceRecognizer_create()

faces = []
labels = []

print("⏳ در حال آموزش چهره...")

for img_name in os.listdir(data_dir):
    img_path = os.path.join(data_dir, img_name)
    img = cv2.imread(img_path, cv2.IMREAD_GRAYSCALE)
    if img is None:
        continue
    faces_rect = face_cascade.detectMultiScale(img)
    for (x, y, w, h) in faces_rect:
        face = img[y:y+h, x:x+w]
        faces.append(face)
        labels.append(0)  # فقط یک نفر

recognizer.train(faces, np.array(labels))
recognizer.save("trained_model.yml")
print("✅ مدل ذخیره شد به نام trained_model.yml")
