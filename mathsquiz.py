# Import required modules
from tkinter import *
from tkinter import messagebox
import random

# Create main application window
root = Tk()
root.title("Maths Quiz")
root.geometry("400x400")
root.resizable(0, 0)
root.configure(bg="#234567")

# Variables to track quiz state
level = 1
num1 = 0
num2 = 0
op = "+"
ans = 0
q_num = 0
attempt = 1
score = 0


# Function to switch between frames using tkraise()
def switch_to_frame(frame):
    frame.tkraise()


# Function to return to the difficulty menu and reset values
def show_menu():
    global q_num, attempt, score
    q_num = 0
    attempt = 1
    score = 0
    e1.delete(0, END)
    lbl_msg.configure(text="")
    switch_to_frame(frame1)


# Function to start the quiz at the chosen difficulty level
def start_quiz(selected_level):
    global level, q_num, attempt, score
    level = selected_level
    q_num = 0
    attempt = 1
    score = 0
    switch_to_frame(frame2)
    next_question()


# Function to generate the next question or show final results
def next_question():
    global num1, num2, op, ans, q_num, attempt

    if q_num == 10:
        show_results()
        return

    q_num = q_num + 1
    attempt = 1

    # Select numbers based on difficulty level
    if level == 1:
        num1 = random.randint(1, 9)
        num2 = random.randint(1, 9)
    elif level == 2:
        num1 = random.randint(10, 99)
        num2 = random.randint(10, 99)
    else:
        num1 = random.randint(1000, 9999)
        num2 = random.randint(1000, 9999)

    # Randomly choose addition or subtraction
    op_choice = random.randint(1, 2)
    if op_choice == 1:
        op = "+"
        ans = num1 + num2
    else:
        op = "-"
        ans = num1 - num2

    lbl_q.configure(text=f"Question {q_num} of 10")
    lbl_score.configure(text=f"Score: {score}")
    lbl_prob.configure(text=f"{num1} {op} {num2} =")
    lbl_msg.configure(text="")
    e1.delete(0, END)


# Helper function to check if input is a valid integer (including negative numbers)
def is_valid_integer(text):
    if text == "":
        return False
    if text[0] == "-":
        return text[1:].isdigit()
    return text.isdigit()


# Function to check the user's submitted answer
def check_answer():
    global attempt, score

    user_input = e1.get().strip()
    if user_input == "":
        messagebox.showwarning("Warning", "Please enter an answer!")
        return

    if not is_valid_integer(user_input):
        messagebox.showerror("Error", "Please enter a valid number!")
        e1.delete(0, END)
        return

    guess = int(user_input)

    if guess == ans:
        if attempt == 1:
            score = score + 10
            messagebox.showinfo("Correct", "Correct! +10 points")
        else:
            score = score + 5
            messagebox.showinfo("Correct", "Correct on second try! +5 points")
        next_question()
    else:
        if attempt == 1:
            attempt = 2
            lbl_msg.configure(text="Wrong answer! Try one more time.")
            e1.delete(0, END)
        else:
            messagebox.showinfo("Wrong", f"Wrong again! The answer was {ans}")
            next_question()


# Function to display final score and rank
def show_results():
    switch_to_frame(frame3)

    if score > 90:
        rank = "A+"
    elif score >= 80:
        rank = "A"
    elif score >= 70:
        rank = "B"
    elif score >= 60:
        rank = "C"
    elif score >= 50:
        rank = "D"
    else:
        rank = "F"

    lbl_final.configure(text=f"Your Final Score: {score} / 100")
    lbl_rank.configure(text=f"Your Rank: {rank}")

    play_again = messagebox.askyesno(
        "Quiz Finished", f"Score: {score}/100 (Rank: {rank})\nPlay again?"
    )
    if play_again:
        show_menu()


# Frame 1: Difficulty Level Selection
frame1 = Frame(root, bg="#234567")
frame1.place(x=0, y=0, width=400, height=400)

Label(frame1, text="DIFFICULTY LEVEL", font=("Roboto", 20), bg="#234567", fg="white").pack(pady=25)
Label(frame1, text="Select a level to start", font=("Roboto", 12), bg="#234567", fg="white").pack(pady=5)

Button(frame1, text="1. Easy", font=("tahoma", 12), bg="#001111", fg="yellow", width=20, command=lambda: start_quiz(1)).pack(pady=10)
Button(frame1, text="2. Moderate", font=("tahoma", 12), bg="#001111", fg="yellow", width=20, command=lambda: start_quiz(2)).pack(pady=10)
Button(frame1, text="3. Advanced", font=("tahoma", 12), bg="#001111", fg="yellow", width=20, command=lambda: start_quiz(3)).pack(pady=10)


# Frame 2: Quiz Questions
frame2 = Frame(root, bg="#234567")
frame2.place(x=0, y=0, width=400, height=400)

lbl_q = Label(frame2, text="Question 1 of 10", font=("tahoma", 12), bg="#234567", fg="white")
lbl_q.place(x=20, y=20)

lbl_score = Label(frame2, text="Score: 0", font=("tahoma", 12), bg="#234567", fg="yellow")
lbl_score.place(x=300, y=20)

lbl_prob = Label(frame2, text="0 + 0 =", font=("Roboto", 22), bg="#234567", fg="white")
lbl_prob.place(x=130, y=90)

e1 = Entry(frame2, font=("tahoma", 14), width=15)
e1.place(x=115, y=155)

Button(frame2, text="Submit Answer", font=("tahoma", 12), bg="#001111", fg="yellow", width=15, command=check_answer).place(x=125, y=205)

lbl_msg = Label(frame2, text="", font=("tahoma", 11), bg="#234567", fg="yellow")
lbl_msg.place(x=100, y=260)

Button(frame2, text="Change Level", font=("tahoma", 10), bg="#001111", fg="white", command=show_menu).place(x=20, y=340)


# Frame 3: Results Screen
frame3 = Frame(root, bg="#234567")
frame3.place(x=0, y=0, width=400, height=400)

Label(frame3, text="QUIZ COMPLETED", font=("Roboto", 20), bg="#234567", fg="white").pack(pady=30)

lbl_final = Label(frame3, text="Your Final Score: 0 / 100", font=("tahoma", 14), bg="#234567", fg="white")
lbl_final.pack(pady=15)

lbl_rank = Label(frame3, text="Your Rank: F", font=("Roboto", 18), bg="#234567", fg="yellow")
lbl_rank.pack(pady=15)

Button(frame3, text="Play Again", font=("tahoma", 12), bg="#001111", fg="yellow", width=15, command=show_menu).pack(pady=10)
Button(frame3, text="Exit", font=("tahoma", 12), bg="#001111", fg="white", width=15, command=root.destroy).pack(pady=10)


# Start on Frame 1
switch_to_frame(frame1)
root.mainloop()