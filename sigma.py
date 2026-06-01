import tkinter as tk
import random

# Global Score Variables
user_score = 0
comp_score = 0

def play(user_choice):
    global user_score, comp_score
    choices = ["Rock", "Paper", "Scissors"]
    computer_choice = random.choice(choices)
    
    # Determine Winner
    if user_choice == computer_choice:
        result = "It's a Tie! 🤝"
        color = "#f1c40f" # Yellow
    elif (user_choice == "Rock" and computer_choice == "Scissors") or \
         (user_choice == "Paper" and computer_choice == "Rock") or \
         (user_choice == "Scissors" and computer_choice == "Paper"):
        result = "You Win! 🎉"
        user_score += 1
        color = "#2ecc71" # Green
    else:
        result = "Computer Wins! 🤖"
        comp_score += 1
        color = "#e74c3c" # Red
        
    # Update Text Displays
    user_label.config(text=f"Your Choice: {user_choice}")
    comp_label.config(text=f"Computer Choice: {computer_choice}")
    result_label.config(text=result, fg=color)
    score_label.config(text=f"Score - You: {user_score} | Computer: {comp_score}")

# Initialize main window
root = tk.Tk()
root.title("Rock Paper Scissors Pro")
root.geometry("440x400")
root.configure(bg="#1a252f")

# Title Header
title = tk.Label(root, text="Rock, Paper, Scissors!", font=("Helvetica", 18, "bold"), fg="#ffffff", bg="#1a252f")
title.pack(pady=15)

# Interactive Scoreboard
score_label = tk.Label(root, text="Score - You: 0 | Computer: 0", font=("Helvetica", 12, "bold"), fg="#ecf0f1", bg="#34495e", width=30, height=1)
score_label.pack(pady=10)

# Choice Buttons Container
btn_frame = tk.Frame(root, bg="#1a252f")
btn_frame.pack(pady=15)

# Styling Config for Buttons
btn_style = {"font": ("Helvetica", 11, "bold"), "width": 10, "height": 2, "bg": "#3498db", "fg": "white", "activebackground": "#2980b9", "activeforeground": "white", "cursor": "hand2"}

rock_btn = tk.Button(btn_frame, text="✊ Rock", **btn_style, command=lambda: play("Rock"))
rock_btn.grid(row=0, column=0, padx=8)

paper_btn = tk.Button(btn_frame, text="✋ Paper", **btn_style, command=lambda: play("Paper"))
paper_btn.grid(row=0, column=1, padx=8)

scissors_btn = tk.Button(btn_frame, text="✌️ Scissors", **btn_style, command=lambda: play("Scissors"))
scissors_btn.grid(row=0, column=2, padx=8)

# Output Feedback Labels
label_style = {"font": ("Helvetica", 12), "fg": "#bdc3c7", "bg": "#1a252f"}

user_label = tk.Label(root, text="Your Choice: -", **label_style)
user_label.pack(pady=4)

comp_label = tk.Label(root, text="Computer Choice: -", **label_style)
comp_label.pack(pady=4)

result_label = tk.Label(root, text="Make your move!", font=("Helvetica", 16, "bold"), fg="#3498db", bg="#1a252f")
result_label.pack(pady=20)

# Run the app
root.mainloop()