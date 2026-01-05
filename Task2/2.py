# Hangman: Implement the wordguessing game with visual
# progress and hints.

import random

# Word list with hints
word_list = [
    ("apple", "A red or green fruit"),
    ("banana", "A yellow curved fruit"),
    ("cherry", "A small red fruit"),
    ("date", "A sweet brown fruit"),
    ("elderberry", "A dark purple berry")
]

def display_hangman(tries):
    """Display visual progress of hangman"""
    stages = [
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / \\
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |     / 
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|/
           |      |
           |      
           -
        """,
        """
           --------
           |      |
           |      O
           |     \\|
           |      |
           |      
           -
        """,
        """
           --------
           |      |
           |      O
           |      |
           |      |
           |      
           -
        """,
        """
           --------
           |      |
           |      O
           |      
           |      
           |      
           -
        """,
        """
           --------
           |      |
           |      
           |      
           |      
           |      
           -
        """
    ]
    return stages[tries]

def play_hangman():
    """Main game function"""
    # Select random word and hint
    word, hint = random.choice(word_list)
    word = word.lower()
    word_letters = set(word)
    alphabet = set('abcdefghijklmnopqrstuvwxyz')
    used_letters = set()
    correct_letters = set()
    
    tries = 6  # Number of wrong guesses allowed
    
    print("\n" + "="*50)
    print("Welcome to Hangman!")
    print("="*50)
    print(f"\nHint: {hint}")
    print(f"Word length: {len(word)} letters")
    print(display_hangman(tries))
    
    # Game loop
    while len(word_letters) > 0 and tries > 0:
        # Display current word state
        word_list_display = [letter if letter in correct_letters else '_' for letter in word]
        print("\n" + " ".join(word_list_display))
        print(f"\nUsed letters: {' '.join(sorted(used_letters))}")
        print(f"Tries remaining: {tries}")
        
        # Get user input
        guess = input("\nGuess a letter: ").lower()
        
        # Validate input
        if len(guess) != 1:
            print("Please enter a single letter!")
            continue
        
        if guess not in alphabet:
            print("Please enter a valid letter!")
            continue
        
        if guess in used_letters:
            print("You've already guessed that letter!")
            continue
        
        used_letters.add(guess)
        
        # Check if guess is correct
        if guess in word_letters:
            correct_letters.add(guess)
            word_letters.remove(guess)
            print(f"Good guess! '{guess}' is in the word.")
        else:
            tries -= 1
            print(f"Sorry, '{guess}' is not in the word.")
            print(display_hangman(tries))
    
    # Game over
    print("\n" + "="*50)
    if tries == 0:
        print("You lost! The word was:", word)
    else:
        print("Congratulations! You guessed the word:", word)
    print("="*50)

# Start the game
if __name__ == "__main__":
    play_hangman()
