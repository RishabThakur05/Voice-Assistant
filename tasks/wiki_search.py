import wikipedia
import time
from speech_engine import speak

def search_wikipedia(command):
    query = command.replace("wikipedia", "").strip()
    if query:
        speak(f"Searching Wikipedia for {query}")
        time.sleep(0.5)
        try:
            result = wikipedia.summary(query, sentences=2)
            speak(result)
        except Exception:
            speak("Sorry, I couldn't find information on that.")
    else:
        speak("Please specify what to search for on Wikipedia.") 