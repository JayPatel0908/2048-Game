import tkinter as tk
import random

class Game2048:
    def __init__(self, master):
        self.master = master
        self.master.title("2048 Game")
        self.game_area = tk.Frame(self.master)
        self.board = [[0]*4 for _ in range(4)]
        self.cells = [[None]*4 for _ in range(4)]
        self.init_grid()
        self.start_game()
        self.master.bind("<Key>", self.key_press)
        self.master.bind("<Button-1>", self.mouse_down)
        self.master.bind("<ButtonRelease-1>", self.mouse_up)
        self.start_x, self.start_y = 0, 0

    def init_grid(self):
        for i in range(4):
            for j in range(4):
                cell = tk.Frame(
                    self.game_area,
                    bg="#CDC1B4",
                    width=100,
                    height=100
                )
                cell.grid(row=i, column=j, padx=5, pady=5)
                t = tk.Label(
                    master=cell,
                    text="",
                    bg="#CDC1B4",
                    justify=tk.CENTER,
                    font=("Helvetica", 24)
                )
                t.grid()
                self.cells[i][j] = t
        self.game_area.grid()

    def start_game(self):
        self.add_random_tile()
        self.add_random_tile()
        self.update_grid()

    def add_random_tile(self):
        empty_cells = [(i, j) for i in range(4) for j in range(4) if self.board[i][j] == 0]
        if empty_cells:
            i, j = random.choice(empty_cells)
            self.board[i][j] = 2 if random.random() < 0.9 else 4

    def update_grid(self):
        for i in range(4):
            for j in range(4):
                value = self.board[i][j]
                if value == 0:
                    self.cells[i][j].config(text="", bg="#CDC1B4")
                else:
                    self.cells[i][j].config(text=str(value), bg=self.get_color(value))
        self.master.update_idletasks()

    def get_color(self, value):
        colors = {
            2: "#EEE4DA", 4: "#EDE0C8", 8: "#F2B179",
            16: "#F59563", 32: "#F67C5F", 64: "#F65E3B",
            128: "#EDCF72", 256: "#EDCC61", 512: "#EDC850",
            1024: "#EDC53F", 2048: "#EDC22E"
        }
        return colors.get(value, "#CDC1B4")

    def key_press(self, event):
        key = event.keysym
        if key == 'Up':
            self.move_up()
        elif key == 'Down':
            self.move_down()
        elif key == 'Left':
            self.move_left()
        elif key == 'Right':
            self.move_right()
        self.update_grid()
        self.add_random_tile()
        self.update_grid()
        if self.is_game_over():
            self.game_over()

    def mouse_down(self, event):
        self.start_x, self.start_y = event.x, event.y

    def mouse_up(self, event):
        dx, dy = event.x - self.start_x, event.y - self.start_y
        if abs(dx) > abs(dy):
            if dx > 0:
                self.move_right()
            else:
                self.move_left()
        else:
            if dy > 0:
                self.move_down()
            else:
                self.move_up()
        self.update_grid()
        self.add_random_tile()
        self.update_grid()
        if self.is_game_over():
            self.game_over()

    def move_up(self):
        self.board = self.transpose(self.board)
        self.board = self.compress(self.board)
        self.board = self.merge(self.board)
        self.board = self.compress(self.board)
        self.board = self.transpose(self.board)

    def move_down(self):
        self.board = self.transpose(self.board)
        self.board = self.reverse(self.board)
        self.board = self.compress(self.board)
        self.board = self.merge(self.board)
        self.board = self.compress(self.board)
        self.board = self.reverse(self.board)
        self.board = self.transpose(self.board)

    def move_left(self):
        self.board = self.compress(self.board)
        self.board = self.merge(self.board)
        self.board = self.compress(self.board)

    def move_right(self):
        self.board = self.reverse(self.board)
        self.board = self.compress(self.board)
        self.board = self.merge(self.board)
        self.board = self.compress(self.board)
        self.board = self.reverse(self.board)

    def compress(self, board):
        new_board = [[0]*4 for _ in range(4)]
        for i in range(4):
            pos = 0
            for j in range(4):
                if board[i][j] != 0:
                    new_board[i][pos] = board[i][j]
                    pos += 1
        return new_board

    def merge(self, board):
        for i in range(4):
            for j in range(3):
                if board[i][j] == board[i][j+1] and board[i][j] != 0:
                    board[i][j] *= 2
                    board[i][j+1] = 0
        return board

    def reverse(self, board):
        new_board = []
        for i in range(4):
            new_board.append([])
            for j in range(4):
                new_board[i].append(board[i][3-j])
        return new_board

    def transpose(self, board):
        new_board = []
        for i in range(4):
            new_board.append([])
            for j in range(4):
                new_board[i].append(board[j][i])
        return new_board

    def is_game_over(self):
        for i in range(4):
            for j in range(4):
                if self.board[i][j] == 0:
                    return False
                if i < 3 and self.board[i][j] == self.board[i+1][j]:
                    return False
                if j < 3 and self.board[i][j] == self.board[i][j+1]:
                    return False
        return True

    def game_over(self):
        game_over_frame = tk.Frame(self.master, width=200, height=100, bg="#FFFFFF")
        game_over_frame.place(relx=0.5, rely=0.5, anchor="center")
        tk.Label(game_over_frame, text="Game Over", bg="#FFFFFF", font=("Helvetica", 24)).pack()
        self.master.update_idletasks()

if __name__ == "__main__":
    root = tk.Tk()
    game = Game2048(root)
    root.mainloop()
