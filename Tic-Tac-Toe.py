import tkinter as tk #a standard library for makeing GUI in python
from tkinter import messagebox  #to display msgs

def check_winner():
    for combo in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:      #win positions
        if buttons[combo[0]]["text"] == buttons[combo[1]]["text"] == buttons[combo[2]]["text"] != "":
            buttons[combo[0]].config(bg="green")
            buttons[combo[1]].config(bg="green")
            buttons[combo[2]].config(bg="green")        #if same then give green color to all buttons
            messagebox.showinfo("Tic-Tac-Toe",f"Player {buttons[combo[0]]["text"]} Wins! ")       #show msg
            root.quit()

#For every click:check index,toggle and then check for winner
def button_click(index):       
    if buttons[index]["text"] == "" and not winner:
       buttons[index]["text"]=current_player
       check_winner()
       toggle_player()

def toggle_player():
    global current_player
    current_player = "X" if current_player == "O" else "O" 
    label.config(text=f"Player {current_player}'s turn")

root=tk.Tk()
root.title("Tic-Tac-Toe")
#now set conditions for buttons
buttons=[tk.Button(root,text="",font=("normal",25),width=6,height=2,command=lambda i=i: button_click(i)) for i in range(9)]

#now arrange buttons in grid so for 3*3
#so use enumerate which give index along with button
for i,button in enumerate(buttons):
    button.grid(row=i //3,column=i % 3)

#set first player to X
current_player="X"
winner=False     #winner not yet 
label=tk.Label(root,text=f"Player {current_player}'s turn",font=("normal",16))
label.grid(row=3,column=0,columnspan=3)

root.mainloop()