
# 📘 Assignment: Hangman Game Challenge

## 🎯 Objective

Build the classic Hangman word-guessing game using Python strings, loops, conditionals, and user input.
By the end of this assignment, you will create a complete game loop with win/lose outcomes.

## 📝 Tasks

### 🛠️	Create the Game Setup

#### Description
Set up the core game data and choose a secret word from a predefined list.
Initialize all values needed to run one round of Hangman.

#### Requirements
Completed program should:

- Store multiple candidate words in a list
- Randomly select one word at the start of the game
- Initialize attempts remaining and data structures for guessed letters


### 🛠️	Build the Guessing Loop

#### Description
Implement the main gameplay loop where the player enters one letter at a time.
Show current progress after each guess and stop when the player wins or runs out of attempts.

#### Requirements
Completed program should:

- Accept letter guesses and display progress in an underscore format such as `_ _ _ _`
- Reduce attempts only for incorrect guesses and show attempts remaining
- End with a clear win message when the word is guessed or a lose message when attempts are exhausted
