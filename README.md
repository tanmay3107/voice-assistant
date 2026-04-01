# FRIDAY (Real-Time Local Voice Assistant) 🎙️🤖

An end-to-end, real-time voice assistant pipeline that captures live microphone audio, transcribes it to text, processes logical responses via a local Large Language Model (LLM), and synthesizes the output back into human speech. 

This upgraded version includes **Conversational Memory**, allowing the assistant to retain context across multiple interactions within a single session, solving the standard "stateless" limitation of base LLM APIs.

## ✨ Key Features

* **Conversational Context (Memory):** Implements a short-term memory bank to retain chat history, allowing for multi-turn conversations, contextual follow-up questions, and natural dialogue flow.
* **Real-Time Speech-to-Text (STT):** Utilizes the `SpeechRecognition` library to capture and transcribe ambient microphone audio on the fly.
* **Local LLM Inference:** Routes transcribed text to a locally hosted GGUF model (via LM Studio) for ultra-fast, privacy-first reasoning.
* **Dynamic Audio Synthesis:** Bypasses OS-level audio constraints by dynamically generating and playing MP3 buffers using Google TTS and Pygame.
* **System Prompt Engineering:** The LLM is strictly constrained via system prompts to provide concise, spoken-word-optimized responses (under 2 sentences) to prevent audio buffer overruns.

## 🛠️ Tech Stack

* **Audio Capture:** `SpeechRecognition`, `PyAudio`
* **Inference Engine:** LM Studio (Localhost API), OpenAI Python Client
* **Text-to-Speech (TTS):** `gTTS` (Google Cloud Voice)
* **Audio Playback:** `pygame.mixer`
* **Memory Architecture:** Volatile Short-Term RAM (Python Lists)
* **Language:** Python 3.10+

## 🚀 Setup & Installation

**1. Install Dependencies**
Ensure you have Python and a working microphone, then install the required audio and AI libraries:

    pip install openai SpeechRecognition gTTS pygame pyaudio

*(Note: If PyAudio fails on Windows, use `pip install pipwin` followed by `pipwin install pyaudio`).*

**2. Start the Local Brain**
Open LM Studio, load your preferred general-instruct model (e.g., Llama-3-8B), and start the Local Inference Server on port 1234.

**3. Run the Assistant**
Execute the main script. Ensure your volume is up and your microphone is unmuted.

    python jarvis.py

## 💻 Architecture Flow

1. **Listen:** The script calibrates to ambient noise and listens for a voice phrase.
2. **Transcribe:** Audio is converted to a plain text string.
3. **Contextualize:** The user's transcribed text is appended to the global `memory_bank` array.
4. **Think:** The *entire* memory bank is sent to the local LLM to generate a context-aware response.
5. **Speak:** The LLM's text response is appended to the memory bank for future context, converted to an MP3, and played back through the system speakers while pausing the listening loop.