# FRIDAY (Real-Time Local Voice Assistant) 🎙️🤖

An end-to-end, real-time voice assistant pipeline that captures live microphone audio, transcribes it to text, processes logical responses via a local Large Language Model (LLM), and synthesizes the output back into human speech. 

This project demonstrates proficiency in streaming data pipelines, hardware interfacing, and local AI orchestration.

## ✨ Key Features

* **Real-Time Speech-to-Text (STT):** Utilizes the `SpeechRecognition` library to capture and transcribe ambient microphone audio on the fly.
* **Local LLM Inference:** Routes transcribed text to a locally hosted GGUF model (via LM Studio) for ultra-fast, privacy-first reasoning.
* **Dynamic Audio Synthesis:** Bypasses OS-level audio constraints by dynamically generating and playing MP3 buffers using Google TTS and Pygame.
* **System Prompt Engineering:** The LLM is strictly constrained via system prompts to provide concise, spoken-word-optimized responses (under 2 sentences) to prevent audio buffer overruns.

## 🛠️ Tech Stack

* **Audio Capture:** `SpeechRecognition`, `PyAudio`
* **Inference Engine:** LM Studio (Localhost API), OpenAI Python Client
* **Text-to-Speech (TTS):** `gTTS` (Google Cloud Voice)
* **Audio Playback:** `pygame.mixer`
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
2. **Transcribe:** Audio is converted to a text string.
3. **Think:** Text is sent to the local LLM with strict formatting guardrails.
4. **Speak:** The LLM's text response is converted to an MP3 and played back through the system speakers while pausing the listening loop.