from transformers import pipeline
from PIL import Image
import os

# Load pre-trained cat vs dog model
model_name = "akahana/vit-base-cats-vs-dogs"
classifier = pipeline("image-classification", model=model_name)

# Get current folder where answer.py is located
folder = os.path.dirname(os.path.abspath(__file__))

# Find all .jpg images in this folder
images = [f for f in os.listdir(folder) if f.lower().endswith(".jpg")]

def classify_image(image_path):
    image = Image.open(image_path).convert("RGB")
    result = classifier(image)[0]  # Take top prediction
    return result["label"], result["score"]

# Run classification on each image
for img in images:
    img_path = os.path.join(folder, img)
    label, score = classify_image(img_path)
    print(f"{img}: {label} ({score:.2f})")
