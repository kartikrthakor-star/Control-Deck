# A36 Control Deck

A lightweight, self-hosted PC remote control dashboard that turns any smartphone into a DIY Stream Deck.

Control your Windows PC over your local Wi-Fi network using a simple web interface. No dedicated mobile app required.

## Features

### Quick Controls
- Launch Spotify
- Launch Discord
- Previous, Play/Pause and Next media controls
- PC volume control
- Mute and unmute audio

### Gaming Center
- Launch Grand Theft Auto V Enhanced
- Launch Counter-Strike 2
- Launch Steam

### Multi-device Support
- Access the dashboard from multiple smartphones.
- No additional mobile application required.
- All connected devices control the same PC.

### Background Startup
- Launch the backend using a Windows batch script.
- Optional hidden background launcher using VBScript.
- Can be configured to start automatically when Windows boots.

## Preview

_Add screenshots of the dashboard here._

## Requirements

- Windows 10 or Windows 11
- Python 3
- A smartphone or other device with a modern web browser
- PC and controlling devices connected to the same local Wi-Fi network

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/kartikrthakor-star/A36-Control-Deck.git
cd A36-Control-Deck
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the backend

```bash
python -m uvicorn main:app --host 0.0.0.0 --port 8000
```

### 6. Open the dashboard

Find your PC's local IPv4 address using:

```powershell
ipconfig
```

On your smartphone, open:

```text
http://YOUR-PC-IP:8000
```

Replace `YOUR-PC-IP` with your computer's local IPv4 address.

## Automatic Startup

The project includes:

- `start_deck.bat` – Starts the backend.
- `start_deck_hidden.vbs` – Starts the backend without displaying a terminal window.

The VBScript launcher can be added to the Windows Startup folder to launch the dashboard automatically after login.

## Project Structure

```text
A36-Control-Deck/
│
├── main.py
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
├── start_deck.bat
├── start_deck_hidden.vbs
│
├── static/
│   ├── style.css
│   └── script.js
│
└── templates/
    └── index.html
```

## Security Notice

This project is intended for use on a trusted local network.

The current backend does not implement authentication. Anyone with network access to the dashboard may be able to trigger its available controls.

Do not expose the server directly to the public internet or configure router port forwarding for it.

## Author

Created by Kartik T. (kT)

## License

This project is licensed under the MIT License. See the `LICENSE` file for details.
