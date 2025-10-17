🔍 String Similarity Checker

A simple Tkinter-based desktop app that compares two strings character by character and calculates their similarity percentage.
It enforces string length rules (10–20 characters) and produces a detailed match report.

🚀 Features

Input two strings (each must be 10–20 characters long)

Character-by-character comparison with:

✅ Match indicators

❌ Mismatch indicators

Similarity percentage calculation

Hover effect on the Compare Strings button

Clear results displayed in a scrollable text box

📦 Requirements

Install the dependencies with:

pip install pillow


(Tkinter is included with Python in most distributions. If not, install it with your OS package manager.)

▶️ How to Run

Save the script as string_similarity_checker.py

Run the script:

python string_similarity_checker.py


The GUI window will open:

Enter two strings (10–20 characters each)

Click Compare Strings

View similarity % and match report

📚 Libraries Used

Tkinter → GUI components

Messagebox → Error handling popup

Pillow (optional) → Included only if you later extend for styled buttons/images

⚡ Notes

If the input strings are shorter than 10 or longer than 20 characters, an error message will appear.

Spaces, punctuation, and underscores (_) are treated as characters.

The shorter string is padded with underscores (_) for fair comparison.