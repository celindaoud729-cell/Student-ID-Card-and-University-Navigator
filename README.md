# Student ID Card & University Navigator Application

A GUI-based Python application built using **Tkinter** designed to streamline student card creation and university faculty navigation for Homs University students.

## Features
* **Student Data Processing:** Collects student information (Name, College, Major, Student ID).
* **QR Code Generation:** Generates a personalized QR code containing student details using the `qrcode` library.
* **Faculty Location Shortcuts:** Integrates interactive map triggers via `webbrowser` to open faculty locations directly.
* **Organized Storage:** Automatically manages target directory structures using Python's `os` module.

## Technologies Used
* **Python 3**
* **Tkinter** (GUI Interface)
* **QRCode Library**
* **OS & Webbrowser Modules**

## How to Run
1. Clone the repository or download the files.
2. Ensure required dependencies are installed:
   ```bash
   pip install qrcode pillow
Run the main application file:
python "student uni ID.py”
