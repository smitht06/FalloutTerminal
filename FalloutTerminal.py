import random
import os
import time
from collections import defaultdict


class FalloutTerminal:
    def __init__(self, difficulty="NORMAL"):
        self.difficulty = difficulty
        self.password_list = []
        self.password = ""
        self.attempts = 4
        self.selected_words = []
        self.guesses = []
        self.word_length = 0

    def clear_screen(self):
        # clear screen
        os.system("cls" if os.name == "nt" else "clear")

    def display_header(self):
        print("=" * 60)
        print("ROBCO INDUSTRIES (TM) TERMLINK PROTOCOL")
        print(f"ATTEMPTS LEFT: {self.attempts}")
        print("=" * 60)

    def generate_words(self):
        # difficulty settings
        difficulties = {
            "EASY": {"word length": 4, "word_count": 8, "attempts": 5},
            "NORMAL": {"word length": 6, "word_count": 12, "attempts": 4},
            "HARD": {"word length": 8, "word_count": 16, "attempts": 3},
            "MASTER": {"word length": 10, "word_count": 20, "attempts": 3},
        }

        settings = difficulties.get(self.difficulty, difficulties["NORMAL"])
        self.word_length = settings["word_length"]
        word_count = settings["word_count"]
        self.attempts = settings["attempts"]

        # generate word list
        word_list = []

        word_pool = [
            "SYSTEM",
            "ACCESS",
            "SECURE",
            "MEMORY",
            "BUFFER",
            "MODULE",
            "SERVER",
            "ROUTER",
            "DATABASE",
            "NETWORK",
            "CONTROL",
            "ANALYSIS",
            "PROTOCOL",
            "FIREWALL",
            "ENCRYPT",
            "DECRYPT",
            "TERMINAL",
            "PASSWORD",
            "FUNCTION",
            "VARIABLE",
            "PROGRAM",
            "COMMAND",
            "EXECUTE",
            "PROCESS",
            "STORAGE",
            "VIRTUAL",
            "ADMIN",
            "CONSOLE",
            "INTERFACE",
            "SECURITY",
        ]

        #filter words by length
        filtered_words = [w for w in word_pool if len(w) == self.word_length]

        #generate words if we dont have enough
        while len(filtered_words) < word_count:
            prefix = random.choice([])
            suffix = random.choice([])
            word = prefix + suffix
            if len(word) == self.word_length or self.word_length >= 8:
                filtered_words.append(word[:self.word_length])

        self.selected_words = random.sample(filtered_words, min(word_count, len(filtered_words)))

        self.password = random.choice(self.selected_words)

        return self.selected_words

    def calculate_likeness(self, guess):
        if len(guess) != len(self.password):
            return 0
        
        likeness = 0
        for i in range(len(guess)):
            if guess[i] == self.password[i]:
                likeness += 1

        return likeness

    
    
    def display_words(self):
        print("\n" + " " * 10 + "AVAILABLE WORDS")
        print("-" * 40)

        for i in range(0, len(self.selected_words), 4):
            row = self.selected_words[i:i+4]
            row_str = ""
            #Highlight guessed words
            for word in row:
                if word in self.guesses:
                    row_str += f"[{word}]".ljust(15)
                else:
                    row_str += f" {word} ".ljust(15)
            print(row_str)
        print()

    
    
    def display_guesses(self):
        if self.guesses:
            print("\nPREVIOUS GUESSES")
            print("-" * 30)
            for guess in self.guesses:likeness = self.calculate_likeness(guess)
            print(f"{guess}: {likeness}/{len(self.password)} correct")
        print()
    
    def play(self):
        self.clear_screen()
        self.generate_words()

        print("Initializing Robco Industries Terminal...")
        time.sleep(1)

        while self.attempts > 0:
            self.clear_screen()
            self.display_header()
            self.display_words()
            self.display_guesses()

            print(f"\nPassword length: {self.word_length} characters")
            print(f"Attempts remaining: {self.attempts}")
            print("\nEnter you guess (or type 'quit' to exit):")

            guess = input("> ").upper().strip()

            if guess == "QUIT":
                print("\nTerminal session terminated.")
                return False

            if guess not in self.selected_words:
                print(f"")

