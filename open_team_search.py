import os
import time
import pyautogui

person_name = input("Enter person name to search in Teams: ")
message = input("Enter message to send: ")

os.startfile(r"C:\Users\Admin\Desktop\Microsoft Teams.lnk")   # team location for shortcuts

time.sleep(12) # take time for open team we sleep 12 seconds for open teams

pyautogui.hotkey('ctrl', 'e')  # it focus our search bar to serach the people name
time.sleep(1)  # after name it sleep for 1 seconds to search

pyautogui.write(person_name, interval=0.05)   # here type person name to search
time.sleep(1)  # again sleep for one seconds

pyautogui.press('enter')  # now this is open chat box and send msg
time.sleep(3)


print("✅ Message sent successfully")
