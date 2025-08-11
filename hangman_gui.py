import tkinter as tk
import random

words = ['apple', 'tiger', 'plane', 'snake', 'grape', 'pavan', 'pravin','krishna', 'asus', 'artificisl']
word = random.choice(words)
guessed = ['_'] * len(word)
attempts_left = 6
guessed_letters = []

def update_display():
    word_label.config(text=' '.join(guessed))
    info_label.config(text=f"Attempts Left: {attempts_left}")
    guessed_label.config(text=f"Guessed Letters: {' '.join(guessed_letters)}")

def guess_letter():
    global attempts_left
    letter = entry.get().lower()
    entry.delete(0, tk.END)

    if len(letter) != 1 or not letter.isalpha():
        result_label.config(text="❌ Enter one alphabet letter.")
        return
    if letter in guessed_letters:
        result_label.config(text="⚠️ Already guessed.")
        return

    guessed_letters.append(letter)

    if letter in word:
        for i, l in enumerate(word):
            if l == letter:
                guessed[i] = letter
        result_label.config(text="✅ Correct!")
    else:
        attempts_left -= 1
        result_label.config(text="❌ Incorrect.")

    update_display()
    check_game_over()

def check_game_over():
    if '_' not in guessed:
        result_label.config(text=f"🎉 You won! The word was: {word}")
        entry.config(state='disabled')
        guess_button.config(state='disabled')
    elif attempts_left == 0:
        word_label.config(text=' '.join(word))
        result_label.config(text=f"💀 Game Over! The word was: {word}")
        entry.config(state='disabled')
        guess_button.config(state='disabled')

def restart_game():
    global word, guessed, attempts_left, guessed_letters
    word = random.choice(words)
    guessed = ['_'] * len(word)
    attempts_left = 6
    guessed_letters = []
    entry.config(state='normal')
    guess_button.config(state='normal')
    result_label.config(text="")
    update_display()

root = tk.Tk()
root.title("Hangman Game")

tk.Label(root, text="🕹️ Hangman Game", font=("Arial", 18)).pack(pady=10)

word_label = tk.Label(root, text=' '.join(guessed), font=("Consolas", 24))
word_label.pack(pady=10)

entry = tk.Entry(root, font=("Arial", 16), width=5, justify='center')
entry.pack()

guess_button = tk.Button(root, text="Guess", command=guess_letter)
guess_button.pack(pady=5)

restart_button = tk.Button(root, text="🔁 Restart", command=restart_game)
restart_button.pack(pady=5)

info_label = tk.Label(root, text=f"Attempts Left: {attempts_left}", font=("Arial", 12))
info_label.pack()

guessed_label = tk.Label(root, text="Guessed Letters: ", font=("Arial", 12))
guessed_label.pack()

result_label = tk.Label(root, text="", font=("Arial", 14))
result_label.pack(pady=10)

update_display()
root.mainloop()
