# WE CRATE A PROJECT THAT STEPS
# Open Notepad
# Sleep 2 seconds
# Type text
# Ctrl + S
# Enter filename
# Enter
import pyautogui
import subprocess
import time

def open_notepad():
    """Open Notepad application"""
    subprocess.Popen(['notepad.exe'])

def sleep_two_seconds():
    """Wait for 2 seconds"""
    time.sleep(2)
def userText():
    """Get user input for text to type"""
    return input("Enter the text you want to write in Notepad: ")

def type_text(text):
    """Type the specified text"""
    pyautogui.typewrite(text)
def savedFileName():
    return input("Enter the filename to save (without extension): ")

def saved_file(fileName):
    """Save the file using Ctrl + S and enter filename"""
    pyautogui.hotkey('ctrl', 's')
    time.sleep(1)  # Wait for save dialog to open
    pyautogui.write(fileName + ".txt", interval=0.05)  # Enter filename
    pyautogui.press('enter')  # Press Enter to save
    
if __name__ == "__main__":
    text_to_type = userText()
    fileNameData=savedFileName()
    open_notepad()
    sleep_two_seconds()
    type_text(text_to_type)
    saved_file(fileNameData)