import speech_recognition as sr
import pyttsx3
from openai import OpenAI
import time

print("🧠 Booting up Real-Time Voice Assistant...")

# 1. Connect to Local Brain (LM Studio)
# Make sure LM Studio Local Server is running on port 1234!
client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

def think(prompt):
    """Sends text to your local LLM and gets a response."""
    response = client.chat.completions.create(
        model="local-model",
        messages=[
            {"role": "system", "content": "You are a helpful, brilliant AI assistant. You must keep your answers extremely concise, under 2 sentences, because you are speaking them out loud."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7
    )
    return response.choices[0].message.content

# 2. Setup Offline Text-to-Speech
engine = pyttsx3.init()
engine.setProperty('rate', 170) # Set speaking speed slightly faster than default

def speak(text):
    """Prints and speaks the text out loud cleanly."""
    print(f"\n🤖 Assistant: {text}")
    
    # We initialize a fresh engine EVERY time it speaks to prevent freezing
    local_engine = pyttsx3.init()
    local_engine.setProperty('rate', 170)
    
    local_engine.say(text)
    local_engine.runAndWait()
    local_engine.stop() # Force it to release the audio driver

# 3. Setup Microphone & Speech Recognition
recognizer = sr.Recognizer()    

speak("System is online. I am listening.")

while True:
    with sr.Microphone() as source:
        print("\n🎙️ Listening... (Speak now)")
        # Quickly calibrate to background noise
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        
        try:
            # Grab the audio from your mic
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=15)
            print("⏳ Processing speech...")
            
            # Convert audio to text 
            # (Using Google's free tier STT for rapid prototyping)
            text = recognizer.recognize_google(audio)
            print(f"🗣️ You: {text}")
            
            # Kill switch
            if "shut down" in text.lower() or "exit" in text.lower():
                speak("Shutting down the system. Goodbye.")
                break
                
            # The Pipeline: Think -> Speak
            start_time = time.time()
            answer = think(text)
            print(f"⏱️ (Thinking took {time.time() - start_time:.2f} seconds)")
            
            speak(answer)
            
        except sr.WaitTimeoutError:
            # Just loops back and listens again if you are quiet
            pass 
        except sr.UnknownValueError:
            print("❌ Sorry, I didn't catch that.")
        except Exception as e:
            print(f"❌ System Error: {e}")