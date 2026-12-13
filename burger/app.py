import tkinter as tk
import logic
import data_store
import pygame
from start import StartScreen
from game_screen import GameScreen
from game_over import GameOverScreen


class HamburgerGame:

    def create_window(self):
        data_store.init_storage()

        self.window = tk.Tk()
        self.window.title("Hamburger Game")
        self.window.geometry("1100x750")
        self.window.resizable(False, False)
        self.window.configure(bg="#F5E6CC")

        self.start_screen = StartScreen()
        self.start_screen.create_start_screen(self.window)
        self.start_screen.game_start_command = self.open_game_screen

    def open_game_screen(self):
        self.start_screen.frame.destroy()
        logic.set_player_name(self.start_screen.player_name)
        self.start_new_game()

    def start_new_game(self):
        logic.restart_game()
        self.game_screen = GameScreen()
        self.game_screen.create_game_screen(
            self.window,
            on_game_over=self.open_game_over_screen
        )

    def open_game_over_screen(self, session_summary):
        self.game_screen.stop()
        self.game_screen.frame.destroy()
        self.game_over_screen = GameOverScreen()
        self.game_over_screen.create_game_over_screen(
            self.window,
            session_summary,
            restart_command=self.restart_game,
            menu_command=self.go_to_menu
        )

    def restart_game(self):
        self.game_over_screen.frame.destroy()
        pygame.mixer.music.play(-1)
        self.start_new_game()

    def go_to_menu(self):
        self.game_over_screen.frame.destroy()
        self.start_screen = StartScreen()
        self.start_screen.create_start_screen(self.window)
        self.start_screen.game_start_command = self.open_game_screen

    def run(self):
        self.window.mainloop()
