# ============================================================
#   Raze — Rule-Based AI Chatbot
#   Concepts: if-else logic, while loop, predefined responses
# ============================================================

import random
import time
import re

# ── Helper: match whole words only (fixes "hi" inside "what", etc.) ──

def word_match(keywords, text):
    """Return True if any keyword matches as a whole word in text."""
    for kw in keywords:
        pattern = r'\b' + re.escape(kw) + r'\b'
        if re.search(pattern, text):
            return True
    return False

# ── Predefined response rules ────────────────────────────────

GREETINGS = ["hello", "hi", "hey", "howdy", "greetings", "sup", "yo", "hiya"]

EXIT_COMMANDS = ["bye", "goodbye", "exit", "quit", "see you", "farewell", "cya"]

RESPONSES = {
    "greeting": [
        "Hi there! Nice to meet you.",
        "Hello! How can I help you today?",
        "Hey! Great to see you here.",
    ],
    "how_are_you": [
        "I'm functioning perfectly — all if-else branches intact!",
        "Running smoothly. Every rule is firing correctly.",
        "Great, thanks for asking!",
    ],
    "name": [
        "I'm Raze — a rule-based AI built with pure if-else logic.",
        "Call me Raze. I was built for Project 1 at DecodeLabs.",
    ],
    "help": [
        "I can handle greetings, answer questions, and chat until you say bye!",
        "Try: hello, how are you, tell me a joke, what is your name, or bye.",
    ],
    "joke": [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "How many programmers does it take to change a lightbulb? None — that's a hardware problem.",
        "Why did the chatbot fail its exam? It only knew if-else — no for loops!",
    ],
    "thanks": [
        "You're welcome! Happy to help.",
        "Anytime! That's what rules are for.",
        "No problem at all!",
    ],
    "weather": [
        "I'm rule-based, so I can't fetch live weather — but I hope it's sunny!",
        "No API access here — I'm pure if-else. Check a weather app!",
    ],
    "fallback": [
        "Hmm, I don't have a rule for that yet. Try: hello, how are you, or tell me a joke.",
        "No matching rule found. My if-else chain didn't catch that one!",
        "I'm rule-based, so I only know what I've been programmed to know.",
    ],
}

# ── Helper functions ─────────────────────────────────────────

def bot_reply(category):
    """Pick a random response from the given category."""
    response = random.choice(RESPONSES[category])
    # Simulate a slight typing delay
    time.sleep(0.4)
    print(f"\n  Bot: {response}\n")

def get_response(user_input):
    """
    Core rule engine — applies if-elif-else logic to decide the response.
    This is the heart of the rule-based chatbot.
    """
    text = user_input.lower().strip()

    # ── Rule 1: Exit commands ──
    if word_match(EXIT_COMMANDS, text):
        time.sleep(0.4)
        print("\n  Bot: Goodbye! The loop has been broken. Come back anytime.\n")
        return "EXIT"

    # ── Rule 2: Greetings ──
    elif word_match(GREETINGS, text):
        bot_reply("greeting")

    # ── Rule 3: How are you ──
    elif "how are you" in text or "how r you" in text or "you okay" in text:
        bot_reply("how_are_you")

    # ── Rule 4: Name / identity ──
    elif "name" in text or "who are you" in text or "what are you" in text:
        bot_reply("name")

    # ── Rule 5: Capabilities / help ──
    elif "help" in text or "what can you do" in text or "capabilities" in text:
        bot_reply("help")

    # ── Rule 6: Joke ──
    elif "joke" in text or "funny" in text or "laugh" in text:
        bot_reply("joke")

    # ── Rule 7: Thanks ──
    elif "thank" in text or "thanks" in text or "thx" in text:
        bot_reply("thanks")

    # ── Rule 8: Weather ──
    elif "weather" in text or "forecast" in text or "rain" in text:
        bot_reply("weather")

    # ── Fallback: No rule matched ──
    else:
        bot_reply("fallback")

    return "CONTINUE"

# ── Main chatbot loop ────────────────────────────────────────

def main():
    print("=" * 55)
    print("   Raze — Rule-Based AI Chatbot")
    print("=" * 55)
    print("   Concepts: while loop · if-else logic · rules")
    print("   Type 'bye' or 'exit' to end the chat.")
    print("=" * 55)

    # Initial greeting from bot
    time.sleep(0.3)
    print("\n  Bot: Hello! I'm Raze. How can I help?\n")

    # ── Continuous loop — runs until user exits ──
    while True:
        try:
            user_input = input("  You: ").strip()

            if not user_input:
                print("\n  Bot: Please type something!\n")
                continue

            result = get_response(user_input)

            # Exit condition — break out of the while loop
            if result == "EXIT":
                break

        except KeyboardInterrupt:
            print("\n\n  Bot: Interrupted! Goodbye.\n")
            break

    print("=" * 55)
    print("   Chat session ended. Loop terminated.")
    print("=" * 55)

# ── Entry point ──────────────────────────────────────────────

if __name__ == "__main__":
    main()