import tkinter as tk
from tkinter import scrolledtext, messagebox
from PIL import Image, ImageTk
import threading
from speech_engine import speak
from recognizer import listen
from tasks import time_task, app_launcher, music_player, web_search, wiki_search

class VoiceAssistantGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Voice Assistant - Rishab")
        self.root.geometry("500x650")
        self.root.resizable(False, False)
        # Logo
        try:
            logo_img = Image.open("logo.png").resize((80, 80))
            self.logo = ImageTk.PhotoImage(logo_img)
            tk.Label(root, image=self.logo).pack(pady=10)
        except Exception:
            tk.Label(root, text="Voice Assistant", font=("Arial", 20, "bold")).pack(pady=10)
        # Status
        self.status_var = tk.StringVar(value="Status: Idle")
        self.status_label = tk.Label(root, textvariable=self.status_var, font=("Arial", 12))
        self.status_label.pack(pady=5)
        # Recognized speech
        tk.Label(root, text="You said:", font=("Arial", 10, "bold")).pack()
        self.user_text = tk.Text(root, height=2, width=50, font=("Arial", 12))
        self.user_text.pack(pady=5)
        # Assistant response
        tk.Label(root, text="Assistant:", font=("Arial", 10, "bold")).pack()
        self.assistant_text = tk.Text(root, height=2, width=50, font=("Arial", 12))
        self.assistant_text.pack(pady=5)
        # Command history
        tk.Label(root, text="Command History:", font=("Arial", 10, "bold")).pack()
        self.history = scrolledtext.ScrolledText(root, height=10, width=58, font=("Arial", 10))
        self.history.pack(pady=5)
        # Start/Stop button
        self.listening = False
        self.listen_btn = tk.Button(root, text="Start Listening", command=self.toggle_listen, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"))
        self.listen_btn.pack(pady=15)
        # Thread safety
        self.lock = threading.Lock()

    def toggle_listen(self):
        if not self.listening:
            self.listening = True
            self.listen_btn.config(text="Stop Listening", bg="#F44336")
            self.status_var.set("Status: Listening...")
            threading.Thread(target=self.listen_loop, daemon=True).start()
        else:
            self.listening = False
            self.listen_btn.config(text="Start Listening", bg="#4CAF50")
            self.status_var.set("Status: Idle")

    def listen_loop(self):
        while self.listening:
            command = listen()
            if not command:
                continue
            self.display_user(command)
            response = self.handle_command(command)
            self.display_assistant(response)
            self.add_history(command, response)
            # After one command, stop listening (single-task mode)
            self.toggle_listen()
            break

    def display_user(self, text):
        self.user_text.delete(1.0, tk.END)
        self.user_text.insert(tk.END, text)

    def display_assistant(self, text):
        self.assistant_text.delete(1.0, tk.END)
        self.assistant_text.insert(tk.END, text)

    def add_history(self, command, response):
        self.history.insert(tk.END, f"You: {command}\nAssistant: {response}\n---\n")
        self.history.see(tk.END)

    def handle_command(self, command):
        command = command.lower()
        if "time" in command:
            time_task.tell_time()
            return "Told the time."
        elif any(x in command for x in ["open", "launch"]):
            app_launcher.open_app(command)
            return f"Tried to open app for: {command}"
        elif "play" in command:
            music_player.play_music(command)
            return f"Tried to play: {command}"
        elif "search" in command:
            web_search.search_web(command)
            return f"Searched the web for: {command}"
        elif "wikipedia" in command:
            wiki_search.search_wikipedia(command)
            return f"Searched Wikipedia for: {command}"
        elif "exit" in command or "quit" in command:
            speak("Goodbye!")
            self.root.quit()
            return "Exiting."
        else:
            speak("Sorry, I didn't understand that.")
            return "Sorry, I didn't understand that."

def main():
    root = tk.Tk()
    app = VoiceAssistantGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main() 