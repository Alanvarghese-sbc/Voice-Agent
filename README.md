# 🎙️ AI Voice Agent — 30 Days of AI Voice Agents (Day 14 Refactored)

## 📌 Project Overview
This project is part of the **30 Days of AI Voice Agents** challenge.  
It is a **fully functional conversational AI agent** that allows users to interact using voice. The agent can:

- Listen to your voice (Speech-to-Text using AssemblyAI)
- Process the text using **Gemini AI** (LLM)
- Respond in natural speech (Text-to-Speech using Murf API)
- Maintain conversation context across multiple messages  

Day 14 focuses on **refactoring the code** for **better readability, modularity, and maintainability**.

---

## 🛠️ Technologies Used
- **Frontend:** HTML, CSS, JavaScript  
- **Backend:** Python, FastAPI  
- **APIs & Services:**  
  - **AssemblyAI** – Speech-to-Text (STT)  
  - **Gemini AI** – Conversational AI / LLM  
  - **Murf** – Text-to-Speech (TTS)  
- **Environment Management:** python-dotenv  
- **Templating:** Jinja2  

---

## 🗂️ Refactored Project Structure
```bash
ai-voice-agent/
│
├─ app.py # Main FastAPI app
├─ requirements.txt # Python dependencies
├─ .env # API keys (not pushed to GitHub)
├─ README.md # Project documentation
│
├─ templates/
│ └─ index.html # Frontend HTML
│
├─ static/
│ ├─ style.css # Frontend CSS
│ ├─ script.js # Frontend JS
│ └─ fallback.mp3 # Fallback audio file
│
├─ services/ # Handles external API logic
│ ├─ stt_service.py # Speech-to-Text logic (AssemblyAI)
│ ├─ tts_service.py # Text-to-Speech logic (Murf)
│ └─ llm_service.py # LLM interaction (Gemini AI)
│
└─ routes/
└─ agent_routes.py # API endpoints for Echo Bot / Agent Chat

```

---

## ⚡ Key Features

- 🎤 **Voice Recording**: Real-time recording via browser.  
- 📝 **Automatic Transcription**: Converts user speech to text using AssemblyAI.  
- 🤖 **LLM Conversational AI**: Context-aware responses using Gemini AI.  
- 🔊 **Text-to-Speech Output**: AI response played back using Murf API.  
- 💬 **Conversation History**: Maintains session-based chat history.  
- 🧹 **Refactored & Modular Code**: STT, TTS, and LLM separated into services.  
- 🛠️ **Logging & Error Handling**: Handles API errors with fallback responses.  
- 🎨 **Interactive Frontend**: Animated record button, chat-style transcript, responsive UI.  

---

## 🖥️ Frontend Overview

- **index.html**: Contains a single-page interface with:
  - Record button
  - Audio playback
  - Transcription output
- **script.js**: Handles recording, sending audio to backend, receiving AI responses, playing audio automatically.  
- **style.css**: Modern responsive design with animated gradients, glow effects, and frosted-glass containers.  

---

## 🏗️ Backend Overview

- **app.py**: Main FastAPI app mounting routes and static files.
- **agent_routes.py**: Contains endpoints:
  - `/echo` – Upload audio, get transcription and TTS
  - `/agent/chat/{session_id}` – Full conversational endpoint maintaining session history
- **services/**:
  - `stt_service.py`: Handles AssemblyAI transcription
  - `tts_service.py`: Handles Murf TTS requests
  - `llm_service.py`: Handles Gemini AI queries  

> ✅ Refactoring Benefits:
> - Clear separation of concerns  
> - Easier maintenance and upgrades  
> - Simplified error handling  
> - Easy to scale for multiple agents  

---

## 🔧 Setup & Installation

### 1️⃣ Clone the repository
```bash
git clone https://github.com/<YOUR_USERNAME>/<YOUR_REPO_NAME>.git
cd <YOUR_REPO_NAME>
```
### 2️⃣ Create a virtual environment
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Linux/Mac
source venv/bin/activate
```
### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```
4️⃣ Configure environment variables
Create a .env file in the root directory:

```bash
MURF_API_KEY=your_murf_api_key
ASSEMBLY_API_KEY=your_assemblyai_api_key
GEMINI_API_KEY=your_gemini_api_key
```
### 5️⃣ Run the FastAPI server
``` bash
uvicorn app:app --reload

```
### 6. Open your browser and visit
```bash
http://localhost:8000. 

```
---
Yes! For **Day 14**, including an **architecture diagram and explanation** in your `README.md` will make it more professional and clearly show how your AI Voice Agent works. Here’s a detailed **architecture section** you can add to your README:

---

## 🏛️ Architecture Overview

### **1. High-Level Flow**

```
User (Browser)
     │
     │  🎤 Record Audio
     ▼
Frontend (index.html + script.js)
     │
     │  📤 Send audio (POST) → FastAPI backend
     ▼
Backend (FastAPI)
 ├─ /agent/chat/{session_id} Endpoint
 │     │
 │     │ 1️⃣ Speech-to-Text (STT)
 │     │    - AssemblyAI (transcribes audio → text)
 │     │
 │     │ 2️⃣ Conversational AI
 │     │    - Gemini AI (LLM) generates response based on session history
 │     │
 │     │ 3️⃣ Text-to-Speech (TTS)
 │     │    - Murf API generates audio from text response
 │     │
 │     ▼
 └─ Returns JSON response:
       {
         "transcription": "User said...",
         "llm_response": "AI reply...",
         "audio_url": "link-to-tts"
       }
     │
     │  📥 Frontend receives JSON
     ▼
Frontend
 ├─ Displays transcription and AI response
 └─ Plays TTS audio automatically
```

---

### **2. Components**

| Component          | Technology / Service  | Responsibility                                               |
| ------------------ | --------------------- | ------------------------------------------------------------ |
| Frontend           | HTML, CSS, JS         | User interface: record audio, show transcription, play audio |
| Backend            | FastAPI               | API endpoints for processing requests                        |
| STT Service        | AssemblyAI            | Converts uploaded audio to text                              |
| LLM Service        | Gemini AI             | Generates context-aware responses                            |
| TTS Service        | Murf API              | Converts AI text responses to speech                         |
| Session Management | Python Dict           | Stores conversation history per session                      |
| Static Assets      | CSS, JS, fallback.mp3 | Frontend UI and fallback audio                               |

---

### **3. Modular Folder Structure**

```
ai-voice-agent/
├─ app.py                  # Main FastAPI app
├─ routes/
│   └─ agent_routes.py     # Endpoints
├─ services/
│   ├─ stt_service.py      # Speech-to-text logic
│   ├─ tts_service.py      # Text-to-speech logic
│   └─ llm_service.py      # AI response generation
├─ templates/
│   └─ index.html          # Frontend
├─ static/
│   ├─ style.css           # Frontend styling
│   ├─ script.js           # Frontend logic
│   └─ fallback.mp3        # Fallback audio
├─ .env                    # API keys (private)
└─ requirements.txt        # Dependencies
```

---

### **4. How the Refactoring Improves Architecture**

* **Separation of Concerns:** STT, TTS, and LLM logic moved to `/services`.
* **Routing Separation:** All endpoints moved to `/routes/agent_routes.py`.
* **Scalability:** Easy to add more endpoints or services in future.
* **Maintainability:** Clear structure, easier debugging, modular design.
* **Logging & Error Handling:** Consistent logging and fallback mechanism for robust behavior.

---

## 🎯 Usage

1. Click **🎙️ Start Recording**.
2. Speak to your AI Agent.
3. Click **⏹️ Stop Recording** to end.
4. View transcription in the textarea.
5. The AI responds with text and plays back TTS automatically.
6. Chat history is maintained per session.

---

## ⚙️ Logging & Error Handling

* Each service has try/catch blocks to prevent crashes.
* Fallback audio (`fallback.mp3`) plays if TTS fails.
* Error messages appear in transcription box for debugging.

---



## 📸 Screenshots 


```

---



