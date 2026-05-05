# 🤖 JARVIS - Advanced Android AI Assistant

**Jarvis** is a powerful, voice-controlled AI assistant that bridges the gap between your PC and Android device. Built with Python and powered by **OpenRouter (GPT-4o-mini)**, Jarvis allows you to control your phone entirely through natural language commands over **USB** or **WiFi**.

---

Demo Link: https://drive.google.com/file/d/1zGj3WLd5rfDItljCC5hwfvG-PB5BoC9J/view?usp=sharing

## 🌟 Key Features

- **🗣️ Natural Voice Interaction**: Fully conversational assistant with English support.
- **📱 Smart Phone Control**: Open any app, make calls, and send SMS via voice.
- **💬 Interactive Messaging**: Multi-turn WhatsApp messaging (Jarvis asks for recipient and message).
- **💻 Auto-Code Writer**: Generate code using AI and watch Jarvis type it into your mobile Notes app line-by-line.
- **🎵 Music Automation**: Search and play songs directly on Spotify or YouTube Music.
- **🌐 Wireless Connection**: Full support for ADB over WiFi (Wireless Debugging).
- **📸 System Utilities**: Take screenshots, check battery, manage volume, and view notifications.
- **🧠 AI Brain**: Powered by OpenRouter for intelligent, context-aware conversations.

---

## 🛠️ Technology Stack

- **Language**: Python 3.x
- **AI Engine**: OpenRouter (GPT-4o-mini)
- **Phone Communication**: ADB (Android Debug Bridge)
- **Voice**: 
  - `SpeechRecognition` (STT)
  - `pyttsx3` (TTS)
- **API**: Requests-based integration with LLMs.

---

## 🚀 Quick Setup

### 1. Prerequisites
- Python installed on your PC.
- Android phone with **Developer Options** enabled.
- **Platform Tools (ADB)** downloaded and placed in `C:\platform-tools`.

### 2. Installation
Clone the repository and install dependencies:
```bash
pip install speech_recognition pyttsx3 requests
```
*(Note: If you face PyAudio issues on Windows, use `pip install pipwin` then `pipwin install pyaudio`).*

### 3. Phone Configuration
1. Go to **Settings > Developer Options**.
2. Enable **USB Debugging**.
3. **Xiaomi/MIUI Users**: You MUST enable **USB Debugging (Security Settings)** to allow Jarvis to open apps and type.

### 4. API Configuration
Open `jarvis/core/ai_brain.py` and add your **OpenRouter API Key**:
```python
self.openrouter_key = "YOUR_API_KEY_HERE"
```

---

## 🎮 How to Run

### Via USB
Connect your phone and run:
```bash
cd jarvis
python run.py
```

### Via WiFi
1. Connect via USB first and run: `adb tcpip 5555`.
2. Find your phone's IP in **Settings > About Phone > Status**.
3. Disconnect USB and run:
```bash
python run.py --wifi YOUR_PHONE_IP
```

---

## 🗣️ Sample Commands

- **"Jarvis, Open WhatsApp"**
- **"Jarvis, Write code for a Binary Search Tree"**
- **"Jarvis, Play 'Starboy' on music"**
- **"Jarvis, Take a screenshot"**
- **"Jarvis, Send an SMS to Shiv"**
- **"Jarvis, How is the weather today?"**

---

## 📁 Project Structure
```text
jarvis_project/
├── jarvis/
│   ├── core/
│   │   ├── ai_brain.py        # AI logic
│   │   └── command_router.py  # Command parsing
│   ├── phone/
│   │   └── android_controller.py # ADB Interface
│   ├── jarvis_main.py         # Main loop
│   └── run.py                 # Entry point
└── README.md
```

---

## ❤️ Credits
Developed with passion as a personal AI companion. **Sir, I am ready!** 🤖🚀
