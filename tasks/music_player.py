import pywhatkit
import time
from speech_engine import speak

def play_music(command):
    # Accepts 'play', 'play song', 'play music', etc.
    for prefix in ["play song", "play music", "play"]:
        if prefix in command:
            song = command.replace(prefix, "").strip()
            if song:
                speak(f"Playing {song} on YouTube")
                time.sleep(0.5)
                pywhatkit.playonyt(song)
                return
    speak("Please specify a song to play.") 