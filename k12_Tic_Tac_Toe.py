import os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import customtkinter as ctk
from tkinter import messagebox
from PIL import Image
import random
from pygame import mixer
mixer.init()
click_sound = mixer.Sound(r"E:\Coding with KJ\Projects\Python Projects\Tic-Tac-Toe Stuff\mouse-click-sound-233951.mp3")
fail_sound = mixer.Sound(r"E:\Coding with KJ\Projects\Python Projects\Tic-Tac-Toe Stuff\fail-234710.mp3")
win_sound = mixer.Sound(r"E:\Coding with KJ\Projects\Python Projects\Tic-Tac-Toe Stuff\goodresult-82807.mp3")

app = ctk.CTk()
app.title("Tic-Tac-Toe")
app.geometry("500x500")
app.resizable(0,0)

background_img = ctk.CTkImage(Image.open(r"E:\Coding with KJ\Projects\Python Projects\Tic-Tac-Toe Stuff\k12_Tic Tac Toe background Frame.png"), size=(500,500))
background_label = ctk.CTkLabel(app, image=background_img, text="")
background_label.pack()

current_player = random.choice(['X','O'])
board = [""] * 9
buttons = []

def check_win():
    winning_combos = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]

    for combo in winning_combos:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] != "":
            return combo
    return None

def check_draw():
    return all(board)

def highlight_winning_combo(combo):
    for index in combo:
        buttons[index].configure(fg_color='green')
        
def reset_game():
    global board, current_player
    board = [""] * 9
    current_player = random.choice(["X","O"])
    first.configure(text=f"'{current_player}' goes first")
    first.place(relx=0.5, rely=0.9, anchor=ctk.CENTER)
    
    
    for button in buttons:
        button.configure(text="", fg_color="white")
    

def on_click(index):
    first.place_forget()
    global current_player
    if board[index] == "":
        board[index] = current_player
        buttons[index].configure(text=current_player)
        click_sound.play()
        
        winning_combo = check_win()
        if winning_combo:
            highlight_winning_combo(winning_combo)
            win_sound.play()
            messagebox.showinfo("Game Over!", f"Player '{current_player}' wins")
            reset_game()
        elif check_draw():
            fail_sound.play()
            messagebox.showinfo('Game Over!', "It's a draw!")
            reset_game()
        else:
            current_player = "O" if current_player == "X" else "X"

first = ctk.CTkLabel(app, text=f"'{current_player}' goes first", width=110,fg_color='black',bg_color='white',text_color='white', corner_radius=12, font=("Arial",15))
first.place(relx=0.5, rely=0.9, anchor=ctk.CENTER)

for i in range(9):
    button = ctk.CTkButton(app,text="",width=100, height=100, font=("Arial", 50), fg_color="white", bg_color='white',hover_color='lightgray', text_color='black', command= lambda i=i: on_click(i))
    buttons.append(button)
    
for i,button in enumerate(buttons):
    row,col = divmod(i, 3)
    button.place(x=col * 110 + 90 , y=row * 110 + 90)

if __name__ == "__main__":
    app.mainloop()
