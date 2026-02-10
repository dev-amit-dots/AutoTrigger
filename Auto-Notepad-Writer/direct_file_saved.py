import tkinter as tk
from tkinter import messagebox
import os

# ---------- Core Function ----------
def save_file_directly(text, filename):
    if not text or not filename:
        messagebox.showerror("Error", "Text and filename cannot be empty")
        return

    # Define folder to save (current folder)
    folder_path = os.getcwd()
    full_path = os.path.join(folder_path, filename + ".txt")

    try:
        with open(full_path, "w", encoding="utf-8") as f:
            f.write(text)
        messagebox.showinfo("Success", f"File saved successfully!\nLocation: {full_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save file:\n{e}")

# ---------- Tkinter UI ----------
def start_saving():
    text = text_entry.get("1.0", tk.END).strip()
    filename = filename_entry.get().strip()
    save_file_directly(text, filename)

root = tk.Tk()
root.title("Direct File Saver")
root.geometry("400x350")
root.resizable(False, False)

tk.Label(root, text="Enter text for file:").pack(anchor="w", padx=10, pady=5)
text_entry = tk.Text(root, height=10)
text_entry.pack(fill="x", padx=10)

tk.Label(root, text="Enter filename (without extension):").pack(anchor="w", padx=10, pady=5)
filename_entry = tk.Entry(root)
filename_entry.pack(fill="x", padx=10)

tk.Button(
    root,
    text="Save File",
    command=start_saving,
    bg="#4CAF50",
    fg="white"
).pack(pady=20)

root.mainloop()
