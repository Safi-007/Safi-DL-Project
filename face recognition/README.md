👤 Face Feature Detection – Multi-Face

A real-time multi-face feature detection app built with MediaPipe, OpenCV, and Tkinter.
The app detects multiple faces from the webcam, draws bounding boxes, and highlights facial features such as eyes, nose, and mouth using MediaPipe Face Mesh.

You can also:

Start/Stop the camera

Record video output (.avi)

Take snapshots (.jpg)

View multiple faces with facial feature labeling

🚀 Features

Face detection using MediaPipe Face Detection

Facial landmarks (mesh contours) with labeled nose, eyes, and mouth

Multi-face support (up to 5 faces at once)

Video recording (output.avi)

Snapshot saving (saved in a snapshots/ folder)

Modern dark-themed Tkinter GUI

Keyboard shortcut: press Q to quit

📦 Requirements

Install the dependencies:

pip install opencv-python
pip install mediapipe
pip install pillow


(Tkinter is usually pre-installed with Python. If not, install it with your OS package manager.)

▶️ How to Run

Clone or download this repository.

Run the script:

python face_feature_detection.py


The GUI window will open:

Open Camera → Starts the webcam feed

Close Camera → Stops the feed

Start Recording → Saves video to output.avi

Take Snapshot → Saves a .jpg in the snapshots/ folder

Press Q → Quit the program

📚 Libraries Used

OpenCV (cv2) → Video capture, image processing, bounding boxes

MediaPipe → Face detection and face mesh landmarks

Pillow (PIL) → Frame conversion for Tkinter

Tkinter → GUI interface

⚡ Notes

Default camera index is 0 (first webcam). Change in code if needed.

Snapshots are auto-saved with a timestamp.

Recording is saved as XVID .avi format.