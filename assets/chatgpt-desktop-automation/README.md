# ChatGPT Desktop Automation

A Windows desktop-automation demonstration using Python, PyAutoGUI, and a user-authorised remote desktop connection.

## Demonstration

The Python demo opens the Windows Run dialog, launches Notepad, moves and clicks the mouse inside the editor, and types a short status message.

- `pyautogui-demo-screenshot.png` — cropped screenshot of the completed task.
- `pyautogui-demo-video.mp4` — cropped screen recording.
- `run-demo.py` — Python automation source.

## Technology

- Python 3.13
- PyAutoGUI 0.9.54
- Windows desktop automation
- Remote Desktop Commander for the authorised remote session
- FFmpeg for screen recording and cropping

## Setup

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install pyautogui
python .\run-demo.py
```

PyAutoGUI's corner failsafe remains enabled. Move the pointer to a screen corner to trigger it and abort automation.

## Security and scope

The demonstration runs only on a device the user has authorised. It opens Notepad and types sample text; it does not access accounts, send messages, or modify user data. The remote-control integration provides the authorised connection; PyAutoGUI performs mouse and keyboard actions inside the Windows session.

An earlier proof of concept used PowerShell, Windows API mouse events, and Windows Script Host. This version adds a separate Python/PyAutoGUI implementation.
