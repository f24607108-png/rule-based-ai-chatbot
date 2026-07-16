"""
Simple Chatbot GUI
-------------------
A self-contained rule-based chatbot with a Tkinter GUI.
No external libraries or API keys needed — just run it.

How to run in VS Code:
1. Open this file in VS Code.
2. Make sure Python is installed and selected as your interpreter
   (bottom right corner of VS Code should show a Python version).
3. Click the "Run Python File" (Play ▶) button in the top-right corner,
   or right-click in the editor and choose "Run Python File in Terminal".
4. A chat window will pop up.
"""

import tkinter as tk
from tkinter import scrolledtext
import random


# ------------------------------
# Chatbot "brain" - simple rule based responses
# ------------------------------
def get_bot_response(user_text: str) -> str:
    text = user_text.lower().strip()

    if not text:
        return "Say something, I'm listening!"

    greetings = ["hi", "hello", "hey", "hola", "yo"]
    if any(word in text for word in greetings):
        return random.choice([
            "Hello there! How can I help you today?",
            "Hi! What's on your mind?",
            "Hey! Good to see you."
        ])

    if "how are you" in text:
        return "I'm just a program, but I'm running smoothly! How about you?"

    if "your name" in text:
        return "I'm ChatBot, your friendly desktop assistant."

    if "bye" in text or "exit" in text or "quit" in text:
        return "Goodbye! Have a great day. (You can close the window now.)"

    if "help" in text:
        return "You can ask me things like 'hello', 'how are you', 'your name', or 'bye'."

    if "time" in text:
        import datetime
        return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}."

    if "date" in text:
        import datetime
        return f"Today's date is {datetime.datetime.now().strftime('%Y-%m-%d')}."

    if "thank" in text:
        return "You're welcome!"

    # default fallback responses
    return random.choice([
        "Interesting! Tell me more.",
        "I'm not sure I understand, but go on.",
        "Can you rephrase that?",
        "Hmm, I don't have an answer for that yet."
    ])


# ------------------------------
# GUI Application
# ------------------------------
class ChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Chatbot")
        self.root.geometry("500x600")
        self.root.configure(bg="#1e1e1e")
        self.root.minsize(400, 500)

        # ----- Chat display area -----
        self.chat_area = scrolledtext.ScrolledText(
            root,
            wrap=tk.WORD,
            state="disabled",
            bg="#252526",
            fg="#ffffff",
            font=("Segoe UI", 11),
            padx=10,
            pady=10,
            borderwidth=0,
        )
        self.chat_area.pack(padx=10, pady=(10, 5), fill=tk.BOTH, expand=True)

        # Tag styling for user vs bot messages
        self.chat_area.tag_config("user", foreground="#4FC3F7", font=("Segoe UI", 11, "bold"))
        self.chat_area.tag_config("bot", foreground="#81C784", font=("Segoe UI", 11, "bold"))
        self.chat_area.tag_config("msg", foreground="#ffffff", font=("Segoe UI", 11))

        # ----- Bottom input frame -----
        input_frame = tk.Frame(root, bg="#1e1e1e")
        input_frame.pack(padx=10, pady=(0, 10), fill=tk.X)

        self.entry = tk.Entry(
            input_frame,
            font=("Segoe UI", 12),
            bg="#3c3c3c",
            fg="#ffffff",
            insertbackground="#ffffff",
            relief=tk.FLAT,
        )
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, ipady=8, padx=(0, 8))
        self.entry.bind("<Return>", self.send_message)
        self.entry.focus()

        self.send_button = tk.Button(
            input_frame,
            text="Send",
            command=self.send_message,
            bg="#0e639c",
            fg="#ffffff",
            activebackground="#1177bb",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            font=("Segoe UI", 11, "bold"),
            padx=15,
        )
        self.send_button.pack(side=tk.RIGHT)

        # Welcome message
        self.display_message("Bot", "Hello! I'm your chatbot. Type something below and press Enter.")

    def display_message(self, sender: str, message: str):
        self.chat_area.configure(state="normal")
        tag = "user" if sender == "You" else "bot"
        self.chat_area.insert(tk.END, f"{sender}: ", tag)
        self.chat_area.insert(tk.END, f"{message}\n\n", "msg")
        self.chat_area.configure(state="disabled")
        self.chat_area.see(tk.END)

    def send_message(self, event=None):
        user_text = self.entry.get()
        if not user_text.strip():
            return

        self.display_message("You", user_text)
        self.entry.delete(0, tk.END)

        bot_reply = get_bot_response(user_text)
        # slight delay feels more natural; keeping it simple/instant here
        self.display_message("Bot", bot_reply)

        if user_text.lower().strip() in ("bye", "exit", "quit"):
            self.root.after(1500, self.root.destroy)


def main():
    root = tk.Tk()
    app = ChatbotGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
