import tkinter as tk
from tkinter import filedialog, messagebox

def save_file_via_dialog(text):
    if not text.strip():
        messagebox.showerror("Error", "Text cannot be empty!")
        return

    # Open Save As dialog
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text files", "*.txt"), ("All files", "*.*")],
        title="Select location and enter filename"
    )

    if not file_path:  # User cancelled
        return

    try:
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(text)
        messagebox.showinfo("Success", f"File saved successfully!\nLocation: {file_path}")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save file:\n{e}")

# ---------- Tkinter UI ----------
def start_saving():
    text = text_entry.get("1.0", tk.END)
    save_file_via_dialog(text)

root = tk.Tk()
root.title("Saved Files System")
root.geometry("450x350")
root.resizable(False, False)

tk.Label(root, text="Enter text for the file:").pack(anchor="w", padx=10, pady=5)
text_entry = tk.Text(root, height=12)
text_entry.pack(fill="x", padx=10)

tk.Button(
    root,
    text="Save File",
    command=start_saving,
    bg="#4CAF50",
    fg="white"
).pack(pady=15)

root.mainloop()
