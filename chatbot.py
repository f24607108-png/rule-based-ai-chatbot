"""
Project 1: Rule-Based AI Chatbot
DecodeLabs Industrial Training Kit - Batch 2026

A deterministic, rule-based chatbot built with pure control flow (no ML).
Demonstrates: input sanitization, dictionary-based intent matching (O(1) lookup),
fallback handling, and a continuous run loop with a clean exit command.
"""

import random

# -------------------------------------------------------------------
# KNOWLEDGE BASE
# Each key is an "intent" (a normalized user input), mapped to one or
# more possible responses. Using a dict gives O(1) lookup instead of
# a long, unstable if-elif ladder.
# -------------------------------------------------------------------
RESPONSES = {
    "hello": ["Hi there! How can I help you today?", "Hello! Good to see you."],
    "hi": ["Hey! What's up?", "Hi there!"],
    "how are you": ["I'm just lines of code, but I'm running smoothly!", "Doing great, thanks for asking!"],
    "what is your name": ["I'm RuleBot, DecodeLabs' Project 1 chatbot.", "You can call me RuleBot."],
    "what can you do": ["I can chat using predefined rules — try 'help' to see commands."],
    "help": ["Try: hello, how are you, what is your name, joke, bye."],
    "joke": ["Why do programmers prefer dark mode? Because light attracts bugs!"],
    "thanks": ["You're welcome!", "Anytime!"],
    "thank you": ["Happy to help!"],
    "bye": ["Goodbye! Have a great day."],
}

EXIT_COMMANDS = {"bye", "exit", "quit"}
FALLBACK_RESPONSES = [
    "I do not understand that yet. Try 'help' to see what I know.",
    "Hmm, I don't have a rule for that. Type 'help' for options.",
]


def sanitize(raw_input: str) -> str:
    """Normalize raw input: lowercase + strip whitespace (Phase 1: Sanitization)."""
    return raw_input.lower().strip()


def get_response(user_input: str) -> str:
    """Look up the sanitized input in the knowledge base with a safe fallback."""
    options = RESPONSES.get(user_input)
    if options:
        return random.choice(options)
    return random.choice(FALLBACK_RESPONSES)


def run_chatbot():
    print("RuleBot: Hello! I'm a rule-based chatbot. Type 'bye' or 'exit' to quit.")

    while True:  # The Heartbeat: continuous loop
        raw_input_text = input("You: ")
        clean_input = sanitize(raw_input_text)

        if clean_input in EXIT_COMMANDS:  # Kill command
            print("RuleBot: Goodbye! Have a great day.")
            break

        reply = get_response(clean_input)
        print(f"RuleBot: {reply}")


if __name__ == "__main__":
    run_chatbot()
