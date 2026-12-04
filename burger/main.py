import tkinter as tk
from start import StartScreen
from game_screen import GameScreen
from game_over import GameOverScreen

class HamburgerGame:

    def create_window(self):

        self.window = tk.Tk()
        self.window.title("Hamburger Game")
        self.window.geometry("1100x750")
        self.window.resizable(False, False)
        self.window.configure(bg="#F5E6CC")

        self.start_screen = StartScreen()
        self.start_screen.create_start_screen(self.window)
        self.start_screen.game_start_command = self.open_game_screen

        self.start_screen.start_button.config(
            command=self.start_screen.create_name_screen
        )
        self.start_screen.continue_button = None

    def open_game_screen(self):

        self.start_screen.frame.destroy()
        self.game_screen = GameScreen()
        self.game_screen.create_game_screen(self.window)

    def run(self):
        self.window.mainloop()

    def open_game_over_screen(self, session_summary):
        self.game_screen.frame.destroy()
        self.game_over_screen = GameOverScreen()
        self.game_over_screen.create_game_over_screen(
            self.window,
            session_summary,
            restart_command=self.restart_game
        )

    def restart_game(self):
        self.game_over_screen.frame.destroy()
        self.game_screen = GameScreen()
        self.game_screen.create_game_screen(self.window)


if __name__ == "__main__":
    game = HamburgerGame()
    game.create_window()
    game.run()