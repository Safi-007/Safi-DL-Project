import tkinter as tk
from tkinter import messagebox

def string_similarity(s1, s2):
    # Check length condition
    if not (10 <= len(s1) <= 20 and 10 <= len(s2) <= 20):
        return "Error: Both strings must be between 10 and 20 characters."

    # Align shorter string with underscores (_) to compare equally
    max_len = max(len(s1), len(s2))
    s1 = s1.ljust(max_len, "_")
    s2 = s2.ljust(max_len, "_")

    # Compare character by character
    matches = 0
    report = []
    for i in range(max_len):
        if s1[i] == s2[i]:
            matches += 1
            report.append(f"{s1[i]} = {s2[i]} ✅")
        else:
            report.append(f"{s1[i]} ≠ {s2[i]} ❌")

    # Calculate similarity percentage
    similarity = (matches / max_len) * 100

    return similarity, report


# --- Tkinter GUI ---
def run_comparison():
    s1 = entry1.get()
    s2 = entry2.get()
    result = string_similarity(s1, s2)

    # Clear previous results
    text_output.delete("1.0", tk.END)

    if isinstance(result, str):
        messagebox.showerror("Input Error", result)
    else:
        similarity, report = result
        text_output.insert(tk.END, f"Similarity: {similarity:.2f}%\n\n")
        text_output.insert(tk.END, "Match Report:\n")
        for line in report:
            text_output.insert(tk.END, f" - {line}\n")


# Hover effect for button
def on_enter(e):
    btn.config(bg="darkgreen", fg="white")

def on_leave(e):
    btn.config(bg="lightgreen", fg="black")


# Create main window
root = tk.Tk()
root.title("String Similarity Checker")
root.geometry("550x450")
root.configure(bg="black")

# Labels and input fields
label1 = tk.Label(root, text="Enter first string (10-20 chars):", fg="white", bg="black", font=("Arial", 11))
label1.pack(pady=5)
entry1 = tk.Entry(root, width=45, bd=3, relief="solid", font=("Consolas", 11))
entry1.pack(pady=5)

label2 = tk.Label(root, text="Enter second string (10-20 chars):", fg="white", bg="black", font=("Arial", 11))
label2.pack(pady=5)
entry2 = tk.Entry(root, width=45, bd=3, relief="solid", font=("Consolas", 11))
entry2.pack(pady=5)

# Button to run comparison
btn = tk.Button(root, text="Compare Strings", command=run_comparison, bg="lightgreen", fg="black",
                font=("Arial", 12, "bold"), bd=3, relief="raised")
btn.pack(pady=15)

# Add hover effects
btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

# Output box
text_output = tk.Text(root, height=12, width=65, bd=4, relief="sunken", font=("Consolas", 10),
                      bg="white", fg="black", wrap="word")
text_output.pack(pady=10)

# Start Tkinter loop
root.mainloop()
