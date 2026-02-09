import pyautogui
import subprocess
import time
import tkinter as tk
from tkinter import messagebox

pyautogui.FAILSAFE = True
def automate_notepad(text, filename):
    if not text or not filename:
        messagebox.showerror("Error", "Text and filename cannot be empty")
        return

    subprocess.Popen(['notepad.exe'])
    time.sleep(2)

    pyautogui.write(text, interval=0.05)

    pyautogui.hotkey('ctrl', 's')
    time.sleep(1)

    pyautogui.write(filename + ".txt", interval=0.05)
    pyautogui.press('enter')

    messagebox.showinfo("Success", "File saved successfully!")
def start_automation():
    text = text_entry.get("1.0", tk.END).strip()
    filename = filename_entry.get().strip()
    automate_notepad(text, filename)

root = tk.Tk()
root.title("Notepad Automation")
root.geometry("400x350")
root.resizable(False, False)

tk.Label(root, text="Enter text for Notepad:").pack(anchor="w", padx=10, pady=5)
text_entry = tk.Text(root, height=8)
text_entry.pack(fill="x", padx=10)

tk.Label(root, text="Enter filename (without extension):").pack(anchor="w", padx=10, pady=5)
filename_entry = tk.Entry(root)
filename_entry.pack(fill="x", padx=10)

tk.Button(
    root,
    text="Create & Save File",
    command=start_automation,
    bg="#4CAF50",
    fg="white"
).pack(pady=20)

root.mainloop()
