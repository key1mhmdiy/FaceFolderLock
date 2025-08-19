import cv2
import os

REAL_FOLDER = "RealSecretFolder"
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("trained_model.yml")

cap = cv2.VideoCapture(0)
print("🕵️ در حال شناسایی چهره...")

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray)

    for (x, y, w, h) in faces:
        face = gray[y:y+h, x:x+w]
        label, confidence = recognizer.predict(face)

        if confidence < 60:
            print("✅ چهره تأیید شد. باز کردن پوشه...")
            os.startfile(REAL_FOLDER)
            cap.release()
            cv2.destroyAllWindows()
            exit()

    cv2.imshow("تشخیص چهره", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
print("❌ دسترسی رد شد. چهره شناسایی نشد.")
