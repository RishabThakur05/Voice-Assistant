import os
import time
import string
from speech_engine import speak

# Mapping of common app names to their executable, shortcut names, or AppUserModelID for Store apps
APP_MAPPINGS = {
    "whatsapp": 'explorer.exe shell:appsFolder\\5319275A.WhatsAppDesktop_cv1g1gvanyjgm!App',
    "chrome": "chrome",
    "calculator": "calc",
    "notepad": "notepad",
    "spotify": "Spotify",
    "edge": "msedge",
    "word": "winword",
    "excel": "excel",
    "powerpoint": "powerpnt",
    "paint": "mspaint",
    "command prompt": "cmd",
    "terminal": "wt",
    "explorer": "explorer",
    "outlook": "outlook",
    "onenote": "onenote",
    "calendar": "outlookcal:",
    "zoom": "Zoom",
    "teams": "Teams",
    "firefox": "firefox",
    "vlc": "vlc",
    # Add more as needed
}

def open_app(command):
    for keyword in ["open", "launch", "play"]:
        if keyword in command:
            app_name = command.split(keyword, 1)[1].strip().lower()
            # Remove punctuation from the app name
            app_name = app_name.strip(string.punctuation + " ")
            if app_name:
                app_to_open = APP_MAPPINGS.get(app_name, app_name)
                speak(f"Opening {app_name}")
                time.sleep(0.5)
                # Special handling for Store apps using explorer.exe shell:appsFolder
                if isinstance(app_to_open, str) and app_to_open.startswith('explorer.exe'):
                    result = os.system(app_to_open)
                else:
                    result = os.system(f'start "" "{app_to_open}"')
                if result != 0:
                    speak(f"Sorry, I couldn't open {app_name}.")
                return
    speak("Please specify an app to open.") 