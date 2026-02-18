import tkinter as tk
from tkinter import messagebox

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe")

        self.current_player = "X"
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self.create_board()

    def create_board(self):
        for row in range(3):
            for col in range(3):
                button = tk.Button(self.root, text=" ", font=("Arial", 30),
                                   width=5, height=2,
                                   command=lambda r=row, c=col: self.click(r, c))
                button.grid(row=row, column=col)
                self.buttons[row][col] = button

    def click(self, row, col):
        if self.buttons[row][col]["text"] == " ":
            self.buttons[row][col]["text"] = self.current_player

            if self.check_winner():
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
                self.reset_board()
                return

            if self.is_draw():
                messagebox.showinfo("Game Over", "It's a draw!")
                self.reset_board()
                return

            self.current_player = "O" if self.current_player == "X" else "X"

    def check_winner(self):
        for i in range(3):
            # Check rows
            if (self.buttons[i][0]["text"] ==
                self.buttons[i][1]["text"] ==
                self.buttons[i][2]["text"] != " "):
                return True

            # Check columns
            if (self.buttons[0][i]["text"] ==
                self.buttons[1][i]["text"] ==
                self.buttons[2][i]["text"] != " "):
                return True

        # Check diagonals
        if (self.buttons[0][0]["text"] ==
            self.buttons[1][1]["text"] ==
            self.buttons[2][2]["text"] != " "):
            return True

        if (self.buttons[0][2]["text"] ==
            self.buttons[1][1]["text"] ==
            self.buttons[2][0]["text"] != " "):
            return True

        return False

    def is_draw(self):
        for row in range(3):
            for col in range(3):
                if self.buttons[row][col]["text"] == " ":
                    return False
        return True

    def reset_board(self):
        for row in range(3):
            for col in range(3):
                self.buttons[row][col]["text"] = " "
        self.current_player = "X"

if __name__ == "__main__":
    root = tk.Tk()
    game = TicTacToe(root)
    root.mainloop()
