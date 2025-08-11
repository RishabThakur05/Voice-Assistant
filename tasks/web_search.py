import pywhatkit
import time
from speech_engine import speak

def search_web(command):
    query = command.replace("search", "").strip()
    if query:
        speak(f"Searching for {query}")
        time.sleep(0.5)
        try:
            pywhatkit.search(query)
        except Exception as e:
            speak("Sorry, I couldn't search the web. Please check your internet connection.")
            print(f"Web search error: {e}")
    else:
        speak("Please specify what to search for.") 