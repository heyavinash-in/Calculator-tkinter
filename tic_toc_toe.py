
import tkinter as tk
from tkinter import messagebox


class Application:

    def __init__(self, root):

        self.root = root
        root.title("Tic Tac Toe")
        root.geometry("520x440")
        root.resizable(False, False)

        # Game variables
        self.current_val = "X"
        self.game_over = False

        # Game title
        self.title_label = tk.Label(
            root,
            text="TIC TAC TOE",
            font=("Arial", 22, "bold")
        )
        self.title_label.place(x=150, y=5)

        # Turn display
        self.status = tk.Label(
            root,
            text="Player X's Turn",
            font=("Arial", 14, "bold")
        )
        self.status.place(x=180, y=330)

        # Create buttons
        self.buttons = []

        for row in range(3):
            for col in range(3):

                index = row * 3 + col

                button = tk.Button(
                    root,
                    text="",
                    font=("Arial", 30, "bold"),
                    command=lambda b=index: self.button_click(b)
                )

                button.place(
                    x=80 + col * 100,
                    y=50 + row * 80,
                    width=100,
                    height=80
                )

                self.buttons.append(button)

        # Winning combinations
        self.winning_combinations = [
            [0, 1, 2],
            [3, 4, 5],
            [6, 7, 8],

            [0, 3, 6],
            [1, 4, 7],
            [2, 5, 8],

            [0, 4, 8],
            [2, 4, 6]
        ]

        # Restart button
        self.restart_button = tk.Button(
            root,
            text="RESTART GAME",
            font=("Arial", 12, "bold"),
            command=self.restart_game
        )

        self.restart_button.place(
            x=185,
            y=370,
            width=150,
            height=40
        )

    # Button click function
    def button_click(self, index):

        if self.game_over:
            return

        button = self.buttons[index]

        # Prevent overwriting
        if button["text"] != "":
            return

        # Display X or O
        button.config(text=self.current_val)

        # Check winner
        if self.check_winner():
            return

        # Check draw
        if all(btn["text"] != "" for btn in self.buttons):

            self.status.config(text="It's a Draw!")

            self.game_over = True
            return

        # Switch player
        if self.current_val == "X":
            self.current_val = "O"
        else:
            self.current_val = "X"

        self.status.config(
            text=f"Player {self.current_val}'s Turn"
        )

    # Winner detection
    def check_winner(self):

        for combo in self.winning_combinations:

            a, b, c = combo

            if (
                self.buttons[a]["text"] ==
                self.buttons[b]["text"] ==
                self.buttons[c]["text"] != ""
            ):

                winner = self.buttons[a]["text"]

                # Highlight winning buttons
                for index in combo:
                    self.buttons[index].config(
                        bg="lightgreen"
                    )

                self.status.config(
                    text=f"Player {winner} Wins!"
                )

                self.game_over = True

                return True

        return False

    # Restart game
    def restart_game(self):

        self.current_val = "X"
        self.game_over = False

        for button in self.buttons:

            button.config(
                text="",
                bg="SystemButtonFace",
                state="normal"
            )

        self.status.config(
            text="Player X's Turn"
        )


# Main program
if __name__ == "__main__":

    root = tk.Tk()

    app = Application(root)

    root.mainloop()
