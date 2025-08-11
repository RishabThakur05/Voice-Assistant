from datetime import datetime
from speech_engine import speak

def tell_time():
    speak("Telling the current time")
    now = datetime.now().strftime("%H:%M")
    speak(f"The time is {now}") 