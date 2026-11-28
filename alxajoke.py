from tkinter import *
from tkinter import messagebox
import random

root = Tk()
root.title("Alexa Tell Me a Joke")
root.geometry("450x340")
root.resizable(0, 0)
root.config(bg="#234567")

setups = []
punchlines = []
current_punchline = ""
has_joke = False


def load_jokes():
    global setups, punchlines
    setups = []
    punchlines = []

    with open("randomJokes.txt", "r") as file_handler:
        lines = file_handler.readlines()

    for each_line in lines:
        line = each_line.rstrip()
        if "?" in line:
            parts = line.split("?")
            setups.append(parts[0] + "?")
            punchlines.append(parts[1])


def tell_joke():
    global current_punchline, has_joke

    if len(setups) == 0:
        load_jokes()

    index = random.randint(0, len(setups) - 1)
    l_setup.configure(text=setups[index])
    l_punchline.configure(text="")
    current_punchline = punchlines[index]
    has_joke = True


def show_punchline():
    if not has_joke:
        messagebox.showwarning("Warning", "Click 'Alexa tell me a Joke' first!")
    else:
        l_punchline.configure(text=current_punchline)


def next_joke():
    tell_joke()


def quit_app():
    root.destroy()


load_jokes()

l_title = Label(root, text="ALEXA JOKE ASSISTANT", font=("Roboto", 18), bg="#234567", fg="yellow")
l_title.place(x=95, y=15)

b_alexa = Button(root, text="Alexa tell me a Joke", font=("tahoma", 12), bg="#001111", fg="yellow", width=22, command=tell_joke)
b_alexa.place(x=115, y=60)

l_setup = Label(root, text="", font=("tahoma", 11), bg="#234567", fg="white", wraplength=400)
l_setup.place(x=25, y=115)

l_punchline = Label(root, text="", font=("tahoma", 11), bg="#234567", fg="yellow", wraplength=400)
l_punchline.place(x=25, y=175)

b_punch = Button(root, text="Show Punchline", font=("tahoma", 11), bg="#001111", fg="white", width=15, command=show_punchline)
b_punch.place(x=55, y=240)

b_next = Button(root, text="Next Joke", font=("tahoma", 11), bg="#001111", fg="yellow", width=15, command=next_joke)
b_next.place(x=245, y=240)

b_quit = Button(root, text="Quit", font=("tahoma", 10), bg="#001111", fg="white", width=12, command=quit_app)
b_quit.place(x=175, y=290)

root.mainloop()