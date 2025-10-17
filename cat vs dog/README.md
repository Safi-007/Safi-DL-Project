🐾 Cat vs Dog Image Classifier 🐾

A simple Tkinter-based GUI application that classifies images of cats and dogs using a pre-trained Vision Transformer (ViT) model from Hugging Face (akahana/vit-base-cats-vs-dogs).

The app allows you to:

Load images from the same folder as the script

Navigate through images (Previous / Next)

Upload your own image (.jpg, .jpeg, .png) for classification

Get predictions (Cat 🐱 or Dog 🐶) with confidence scores

📦 Requirements

Install the following Python libraries before running the script:

pip install transformers
pip install pillow
pip install torch torchvision torchaudio


(If you don’t already have Tkinter, install it via your OS package manager. On Windows, it usually comes pre-installed.)

🚀 How to Run

Clone or download this repository.

Place some .jpg images in the same folder as the script.

Run the Python script:

python cat_dog_classifier.py


The GUI will open:

Use Previous / Next buttons to browse images.

Click Upload Image to select an image from your computer.

The app will display the prediction (Cat/Dog) with a confidence score.

🖼️ Example

fluffy.jpg → cat (0.98)

buddy.jpg → dog (0.95)

📚 Libraries Used

transformers
 → For loading the pre-trained ViT model

Pillow (PIL) → For image handling

Tkinter → For the GUI

Torch → Backend for the Hugging Face model

⚡ Notes

By default, the script looks for .jpg files in the same folder.

You can upload .jpg, .jpeg, or .png files using the Upload Image button.

Predictions are made using the top-1 class (highest confidence).