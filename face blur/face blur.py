import cv2
import tkinter as tk
from tkinter import ttk
from PIL import Image, ImageTk
import threading

# --- Global flags ---
camera_running = False
blur_enabled = True
cap = None
thread = None

# Load Haar cascade
cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
face_cascade = cv2.CascadeClassifier(cascade_path)


def face_blur_frame(frame):
    """Detect multiple faces and blur them with red boxes."""
    global blur_enabled
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)
    )

    for (x, y, w, h) in faces:
        x1, y1 = max(x, 0), max(y, 0)
        x2, y2 = min(x + w, frame.shape[1]), min(y + h, frame.shape[0])
        roi = frame[y1:y2, x1:x2]

        if roi.size == 0:
            continue

        if blur_enabled:
            # Strong blur
            kW = (w // 2) | 1
            kH = (h // 2) | 1
            blurred_roi = cv2.GaussianBlur(roi, (kW, kH), 0)
            frame[y1:y2, x1:x2] = blurred_roi

        # Red box
        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 2)

    return frame


def video_loop():
    global cap, camera_running
    while camera_running:
        ret, frame = cap.read()
        if not ret:
            continue

        frame = face_blur_frame(frame)
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        img = Image.fromarray(frame)
        imgtk = ImageTk.PhotoImage(image=img)
        video_label.imgtk = imgtk
        video_label.config(image=imgtk)

    if cap is not None:
        cap.release()


def start_camera():
    global cap, camera_running, thread
    if not camera_running:
        cap = cv2.VideoCapture(0)
        camera_running = True
        thread = threading.Thread(target=video_loop, daemon=True)
        thread.start()


def stop_camera():
    global camera_running
    camera_running = False
    video_label.config(image="")  # clear display


def toggle_blur():
    global blur_enabled
    blur_enabled = not blur_enabled
    blur_btn.config(text="Blur: ON" if blur_enabled else "Blur: OFF")


# --- Tkinter UI ---
root = tk.Tk()
root.title("Face Blur Camera")
root.geometry("800x600")
root.configure(bg="#1a2a3a")

style = ttk.Style()
style.theme_use("clam")
style.configure("TButton", font=("Arial", 14), padding=10, background="#4CAF50", foreground="white")
style.map("TButton", background=[("active", "#357a38")])

# Video display area
video_label = tk.Label(root, bg="black")
video_label.pack(expand=True, fill="both", padx=10, pady=10)

# Buttons
btn_frame = tk.Frame(root, bg="#1a2a3a")
btn_frame.pack(pady=20)

start_btn = ttk.Button(btn_frame, text="Camera ON", command=start_camera)
start_btn.grid(row=0, column=0, padx=10)

stop_btn = ttk.Button(btn_frame, text="Camera OFF", command=stop_camera)
stop_btn.grid(row=0, column=1, padx=10)

blur_btn = ttk.Button(btn_frame, text="Blur: ON", command=toggle_blur)
blur_btn.grid(row=0, column=2, padx=10)

# Run UI
root.mainloop()
