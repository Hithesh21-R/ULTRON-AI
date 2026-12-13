
# 🔴 ULTRON AI — Personal AI Assistant

![Platform](https://img.shields.io/badge/Platform-Windows-blue)
![Python](https://img.shields.io/badge/Python-3.13-green)
![AI](https://img.shields.io/badge/AI-Hybrid-red)
![Status](https://img.shields.io/badge/Status-Working-brightgreen)

## 🚀 Overview

ULTRON AI is a JARVIS-inspired personal AI assistant
deployed on Windows using the OpenUltron framework.

This project focuses on hybrid AI integration, voice
interaction, local model execution, cloud connectivity,
and automated Windows startup.

## ✨ Features

- Voice-enabled AI conversations
- Cloud and local AI integration
- NVIDIA NIM connectivity
- Ollama local model support
- Faster Whisper speech recognition
- Neural voice output
- Interactive ULTRON dashboard
- Windows startup automation

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend |
| Node.js | Frontend environment |
| Vite | Frontend development server |
| NVIDIA NIM | Cloud AI inference |
| OmniRoute | AI model routing |
| Ollama | Local AI inference |
| Faster Whisper | Speech recognition |
| Edge TTS | Voice output |
| Windows CMD | Startup automation |

## 🧠 AI Models

- Cloud: NVIDIA Nemotron 3.5 Lightning 30B A3B
- Local: Qwen 3.5 2B
- Routing combo: jarvis-free

## ⚙️ System Architecture

```mermaid
flowchart TD
    A[User Voice or Text] --> B[ULTRON Interface]
    B --> C[Python Backend]
    C --> D[OmniRoute]
    D --> E[NVIDIA NIM]
    C --> F[Ollama Local Model]
    E --> G[AI Response]
    F --> G
    G --> H[Voice Output]
```

## 💻 System Requirements

- Windows 10 or 11
- Intel Core i5 or equivalent
- 8 GB RAM
- Python
- Node.js
- Git
- Ollama
- NVIDIA GPU optional

## 🔧 Starting the Application

Start OmniRoute:

```powershell
omniroute.cmd --no-open
```

Start the backend:

```powershell
cd "$HOME\OpenUltron"
.\.venv\Scripts\jarvis.exe serve
```

Start the frontend:

```powershell
cd "$HOME\OpenUltron\frontend"
npm.cmd run dev
```

Open the dashboard:

http://localhost:5173/jarvis

## 🌐 Service Ports

| Service | Port |
|---|---|
| OmniRoute | 20128 |
| ULTRON Backend | 8000 |
| Frontend | 5173 |

## 🔐 Security

- Never publish API keys or .env files.
- Restrict local services to localhost.
- Enable authentication where required.
- Review cloud provider usage limits.
- Avoid exposing inference APIs publicly.

## 📈 Future Improvements

- Multilingual voice interaction
- Android application
- Silent background startup
- Advanced memory integration
- Improved security and authentication
- Wake-word activation

## 👨‍💻 Implementation

Hithesh Raj
Digital Forensics specialist

My contributions focus on deployment, AI integration,
configuration, troubleshooting and startup automation.

## 🙏 little bit Credits for 

Suppoted by :
https://github.com/codeWithNitish01/OpenUltron

Special thanks to the original developer, contributors,
and the OpenJarvis community.
