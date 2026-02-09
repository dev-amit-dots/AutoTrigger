import os
import time
import pyautogui

# Open Teams
os.startfile(r"C:\Users\Admin\Desktop\Microsoft Teams.lnk")

# Wait for Teams to fully load
time.sleep(12)   # adjust if needed

# Press Ctrl+E (Teams search shortcut)
pyautogui.hotkey('ctrl', 'e')
time.sleep(1)

# Type person name
pyautogui.write('John Doe', interval=0.05)
time.sleep(1)

# Press Enter to open chat
pyautogui.press('enter')
time.sleep(2)

# Type message
pyautogui.write('Hi', interval=0.05)

# Send message
pyautogui.press('enter')
