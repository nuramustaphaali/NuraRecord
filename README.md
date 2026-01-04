# NuraRecord 📸

**NuraRecord** is a lightweight, Python-based screen capture and recording utility designed for Windows. It features a precise snipping tool, system tray integration, and smart frame synchronization for smooth recording on low-spec hardware.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6)
![License](https://img.shields.io/badge/License-MIT-green)

## ✨ Features

* **Region Capture:** Select exactly what you want to capture with a "Snipping Tool" overlay.
* **Screen Recording:** Record video (`.avi`) of specific regions with audio feedback.
* **Smart Sync:** Automatically adjusts frame rates to prevent "fast-forward" glitches on slower PCs.
* **System Tray:** Minimized background operation with Quick Actions.
* **HUD Overlay:** Floating timer and controls (Pause/Resume/Stop) while recording.
* **Interactive Feedback:** Visual flash effects and distinct sounds for Start, Stop, and Snap.
* **Recent Files:** Quickly access your last 5 captures from the tray menu.

## 🚀 Installation

1.  **Clone the repository**
    ```bash
    git clone [https://github.com/nuramustaphaali/NuraRecord.git](https://github.com/nuramustaphaali/NuraRecord.git)
    cd NuraRecord
    ```

2.  **Create a Virtual Environment**
    ```bash
    python -m venv venv
    # Activate it:
    # Windows:
    venv\Scripts\activate
    ```

3.  **Install Dependencies**
    ```bash
    pip install pillow opencv-python numpy pystray keyboard
    ```

## 🎮 Usage

Run the application:
```bash
py src/main.py

```

### Hotkeys

* **`Ctrl + Shift + S`**: Open Snipping Tool (Take Screenshot or Start Recording)

### Controls

* **Right-Click Tray Icon**: Access menu, Recent Files, and Settings.
* **Drag Icon**: You can drag the NuraRecord icon from the hidden tray to your main taskbar for visibility.

## 📂 Project Structure

```
NuraRecord/
├── src/
│   ├── core/         # Capture & Recording engines
│   ├── ui/           # Tray, HUD, Snipper, Icons
│   ├── utils/        # Config, Logger, Feedback
│   └── main.py       # Entry point
├── logs/             # Error logs
└── README.md

```

## 🤝 Contributing

Contributions are welcome! Please read `CONTRIBUTING.md` for details.

## 📄 License

This project is licensed under the MIT License - see the `LICENSE` file for details.

```

```