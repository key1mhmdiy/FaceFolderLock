# 🔐 Face Recognition Door Unlocker

A simple face recognition system that unlocks a secret folder when **your face is recognized**. Built with OpenCV and Python, this project uses the LBPH algorithm to verify identity in real-time.

![Face Recognition Demo](demo.gif) <!-- Optional: Add a GIF or screenshot later -->

## 🚀 Overview

This project turns your webcam into a **face-activated lock system**:
- Captures your face in `collect_faces.py`
- Trains a model using LBPH (Local Binary Patterns Histograms)
- Runs real-time recognition in `face_unlocker.py`
- Automatically opens a protected folder if you're verified ✅
- Press `Q` to quit or exits if no match is found ❌

Great for learning computer vision, personal security experiments, or adding a cool touch to your projects!

---

## 📦 Features

- 📸 Real-time face capture
- 🔍 LBPH Face Recognition (no deep learning required)
- 📁 Auto-opens `RealSecretFolder` on successful match
- 🛑 Safe exit with `Q` key
- 🖼️ Built with OpenCV and pure Python

---

## 🛠️ Requirements

- Python 3.6+
- OpenCV with contrib modules

Install dependencies:
```bash
pip install opencv-python opencv-contrib-python

## 🧪 How to Use

### Step 1: Collect Your Face Images
Run the collector script to save 20 face images:

```bash
python collect_faces.py

👉 Look at the camera straight, then move slightly (left, right, up) for better training.
Press Q or wait until 20 images are captured.

Images will be saved in my_face/.

Step 2: Train the Model
Create a file called train_model.py with the following code:

Then run:
python train_model.py

Step 3: Run Face Unlocker
Start the recognition system:
python face_unlocker.py

👉 If your face is recognized with high confidence, the RealSecretFolder will open automatically.

Press Q to exit at any time.