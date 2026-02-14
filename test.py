import pyautogui
import time

# Pause duration after each PyAutoGUI call
pyautogui.PAUSE = 1

# Safety feature: move mouse to top-left corner to stop script
pyautogui.FAILSAFE = True

# Wait 3 seconds so you can see automation start
print("Starting in 3 seconds...")
time.sleep(3)

# Open Run dialog (Windows + R)
pyautogui.hotkey('win', 'r')

# Type notepad and press Enter
pyautogui.write('notepad')
pyautogui.press('enter')

# Wait for Notepad to open
time.sleep(2)

# Type some text
pyautogui.write('Hello Balaji! This is a simple PyAutoGUI test script.', interval=0.05)
pyautogui.press('enter')
pyautogui.write('Automation testing made easy!')

# Save file (Ctrl + S)
pyautogui.hotkey('ctrl', 's')

# Wait for Save dialog
time.sleep(2)

# Type file name
pyautogui.write('pyautogui_test.txt')

# Press Enter to save
pyautogui.press('enter')

# Close Notepad (Alt + F4)
pyautogui.hotkey('alt', 'f4')

print("Automation completed!")
