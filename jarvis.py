import speech_recognition as sr
from gtts import gTTS
import pygame
import os
import time
from openai import OpenAI

print("🧠 Booting up Real-Time Voice Assistant (Cloud Voice Edition)...")

# 1. Connect to Local Brain (LM Studio)
client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

memory_bank = [
    {"role": "system", "content": "You are JARVIS, a helpful, conversational voice assistant. Never use 'Q:' or 'A:' in your responses. Speak naturally in plain text. Keep answers under 2 sentences."}
]

def think(prompt):
    global memory_bank
    
    # 1. Add the user's new question
    memory_bank.append({"role": "user", "content": prompt})
    
    # -> ADD THIS LINE TO DEBUG <-
    print(f"\n🧠 [DEBUG] Sending this memory to the AI: {memory_bank}\n")
    
    # 2. Send the ENTIRE memory bank
    response = client.chat.completions.create(
        model="local-model",
        messages=memory_bank,
        temperature=0.3
    )
    
    answer = response.choices[0].message.content
    
    # 3. Add the AI's answer to the memory bank so it remembers it for next time!
    memory_bank.append({"role": "assistant", "content": answer})
    
    return answer

# 2. Setup Robust Audio Engine (gTTS + Pygame)
pygame.mixer.init()

def speak(text):
    """Generates MP3 and plays it using Pygame."""
    print(f"\n🤖 Assistant: {text}")
    try:
        # Create the audio file using Google's cloud voice
        tts = gTTS(text=text, lang='en', slow=False)
        filename = "response.mp3"
        tts.save(filename)
        
        # Play the audio file
        pygame.mixer.music.load(filename)
        pygame.mixer.music.play()
        
        # Keep the script running while the audio plays
        while pygame.mixer.music.get_busy():
            time.sleep(0.1)
            
        # Unload the file so we can overwrite it next time
        pygame.mixer.music.unload()
        
    except Exception as e:
        print(f"❌ Audio Error: {e}")

# 3. Setup Microphone & Speech Recognition
recognizer = sr.Recognizer()

speak("System is online. I am listening.")

while True:
    with sr.Microphone() as source:
        print("\n🎙️ Listening... (Speak now)")
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=15)
            print("⏳ Processing speech...")
            
            text = recognizer.recognize_google(audio)
            print(f"🗣️ You: {text}")
            
            if "shut down" in text.lower() or "exit" in text.lower():
                speak("Shutting down the system. Goodbye.")
                break
                
            start_time = time.time()
            answer = think(text)
            print(f"⏱️ (Thinking took {time.time() - start_time:.2f} seconds)")
            
            speak(answer)
            
        except sr.WaitTimeoutError:
            pass 
        except sr.UnknownValueError:
            print("❌ Sorry, I didn't catch that.")
        except Exception as e:
            print(f"❌ System Error: {e}")