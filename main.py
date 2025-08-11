from speech_engine import speak
from recognizer import listen
from tasks import time_task, app_launcher, music_player, web_search, wiki_search

def main():
    speak("Hello! How can I help you today?")
    while True:
        command = listen()
        if not command:
            continue
        command = command.lower()
        if "time" in command:
            time_task.tell_time()
        elif any(x in command for x in ["open", "launch"]):
            app_launcher.open_app(command)
        elif "play" in command:
            music_player.play_music(command)
        elif "search" in command:
            web_search.search_web(command)
        elif "wikipedia" in command:
            wiki_search.search_wikipedia(command)
        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            break
        else:
            speak("Sorry, I didn't understand that.")

if __name__ == "__main__":
    main() 