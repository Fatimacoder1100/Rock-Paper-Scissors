import tkinter as tk 
import random

#main window
root = tk.Tk()
root.title("Rock Paper Scissors Game")
root.geometry("420x360")
root.config(bg = "LightBlue")

#options for the game
options = ["Rock", "Paper", "Scissors"]

#function for creating the game
def play(user_choice):
    # Debug prints so you can see button clicks when running from a terminal
    print("play() called with:", user_choice)
    computer_choice = random.choice(options)
    print("computer_choice:", computer_choice)
    result_label.config(text=f"User choice: {user_choice}\nComputer choice: {computer_choice}")

    # Use a mapping of what each choice beats to simplify the logic
    wins = {"Rock": "Scissors", "Paper": "Rock", "Scissors": "Paper"}

    if user_choice == computer_choice:
        final_result.config(text="Result: It's a tie!")
    elif wins.get(user_choice) == computer_choice:
        final_result.config(text="RESULT: You win!")
    else:
        final_result.config(text="RESULT: Computer wins!")

title = tk.Label(root, text = "Rock Paper Scissors", font = ("Arial", 20), bg = "Lightpink")
title.pack(pady=10)

#button for user to choose
button = tk.Button(root, text = "Rock", font = ("Pixel", 14),width = 10 ,command = lambda : play("Rock"))
button.pack(pady=5)

button = tk.Button(root, text = "Paper", font = ("Pixel", 14),width = 10 ,command = lambda : play("Paper"))
button.pack(pady=5)
                   
button = tk.Button(root, text = "Scissors", font = ("Pixel", 14),width = 10 ,command = lambda : play("Scissors"))
button.pack(pady=5)

# label to show the result (give visible initial text and a border)
result_label = tk.Label(root, text="User choice: -", font=("Arial", 12), bg="Yellow", bd=2, relief="groove")
result_label.pack(pady=8)

final_result = tk.Label(root, text="Result: -", font=("Arial", 12), bg="lightGreen", bd=2, relief="groove")
final_result.pack(pady=8)

root.mainloop()