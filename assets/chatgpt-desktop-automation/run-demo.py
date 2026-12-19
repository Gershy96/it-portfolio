from pathlib import Path
import time
import pyautogui

# Safe desktop demonstration: opens Notepad and types a short test message.
# PyAutoGUI's corner failsafe remains enabled.
pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.4

message = """CHATGPT DESKTOP AUTOMATION - PYTHON DEMO

Task: Open Notepad, click in the editor, and enter text.

Automation: Python + PyAutoGUI
Control: User-authorised remote desktop session

Status: Mouse and keyboard actions completed.
"""

# Open the Windows Run dialog and launch Notepad.
pyautogui.hotkey("win", "r")
time.sleep(1)
pyautogui.write("notepad", interval=0.08)
pyautogui.press("enter")
time.sleep(2)

# Click in the editor and type the demonstration text.
width, height = pyautogui.size()
pyautogui.moveTo(width // 2, height // 2, duration=0.5)
pyautogui.click()
pyautogui.write(message, interval=0.025)

print("PYAUTOGUI_DEMO_COMPLETED")
