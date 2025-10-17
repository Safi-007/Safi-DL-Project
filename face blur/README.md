🎥 Face Blur Camera

A real-time face detection and blurring app built with OpenCV and Tkinter.
The app uses a Haar Cascade Classifier to detect faces and applies a strong Gaussian blur to protect privacy.
It also draws a red bounding box around detected faces.

🚀 Features

Detects multiple faces in real-time from your webcam.

Applies a strong blur effect to detected faces.

Toggle blur on/off (Blur: ON / OFF).

Simple GUI with Start/Stop Camera controls.

Uses threading so the UI remains responsive.

📦 Requirements

Install the required libraries:

pip install opencv-python
pip install pillow


(Tkinter usually comes pre-installed with Python. If not, install it via your OS package manager.)

▶️ How to Run

Clone or download this repository.

Run the script:

python face_blur_camera.py


A GUI window will appear:

Camera ON → Starts the webcam.

Camera OFF → Stops the webcam feed.

Blur: ON/OFF → Toggle face blurring while still showing red bounding boxes.

📚 Libraries Used

OpenCV (cv2) → Face detection (Haar cascade) and blurring.

Pillow (PIL) → Convert OpenCV frames for Tkinter display.

Tkinter → GUI interface.

threading → Keeps camera loop smooth without freezing the UI.

⚡ Notes

Haar cascade file is automatically loaded from cv2.data.haarcascades.

Webcam index 0 is used (default camera). Change in code if needed.

For best results, ensure good lighting