import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk
import pygame

class StartScreen:

    def create_start_screen(self, window):
        self.window = window
        self.frame = tk.Frame(self.window)
        self.frame.pack(fill="both", expand=True)

        self.restaurant_image = Image.open("images/restaurant.png")
        self.restaurant_image = self.restaurant_image.resize((1100, 750))
        self.restaurant_photo = ImageTk.PhotoImage(self.restaurant_image)

        self.background_label = tk.Label(
            self.frame,
            image=self.restaurant_photo
        )
        self.background_label.place(
            x=0, y=0,
            relwidth=1,
            relheight=1
        )
        if not pygame.mixer.get_init():
            pygame.mixer.init()
        pygame.mixer.music.load("sound/music.mp3")
        pygame.mixer.music.set_volume(0.3)
        pygame.mixer.music.play(-1)
        self.music_on = True

        self.start_button = tk.Button(
            self.frame,
            text="▶",
            font=("Arial", 30, "bold"),
            bg="#FF0707",
            fg="white",
            activebackground="#BB0000",
            activeforeground="white",
            relief="flat",
            bd=0,
            width=3,
            height=1,
            cursor="hand2",
            command=self.create_name_screen
        )

        self.start_button.place(
            x=550, y=530,
            anchor="center"
        )


        self.music_button = tk.Button(
            self.frame,
            text="♫",
            font=("Arial", 18, "bold"),
            bg="#00FF00",
            fg="white",
            activebackground="#25CC03",
            activeforeground="white",
            relief="flat",
            bd=0,
            width=3,
            cursor="hand2",
            command=self.control_music
        )

        self.music_button.place(
            x=1040, y=35,
            anchor="center"
        )

    def control_music(self):

        if self.music_on:
            pygame.mixer.music.pause()
            self.music_button.config(text="🔇")
            self.music_on = False

        else:
            pygame.mixer.music.unpause()
            self.music_button.config(text="♫")
            self.music_on = True

    def create_name_screen(self):

        self.frame.destroy()
        self.frame = tk.Frame(self.window)
        self.frame.pack(fill="both", expand=True)

        self.username_image = Image.open("images/username_photo.jpeg")
        self.username_image = self.username_image.resize((1100, 750))
        self.username_photo = ImageTk.PhotoImage(self.username_image)

        self.background_label = tk.Label(
            self.frame,
            image=self.username_photo
        )
        self.background_label.place(
            x=0, y=0,
            relwidth=1,
            relheight=1
        )

        self.name_label = tk.Label(
            self.frame,
            text="Chef?",
            font=("Trebuchet MS", 16, "bold"),
            fg="#863C00",
            bg="#F8F3D5",
            relief="flat"
        )
        self.name_label.place(
            x=550, y=320,
            anchor="center"
        )

        self.name_entry = tk.Entry(
            self.frame,
            font=("Arial", 18),
            width=30,
            justify="center",
            bg="#FFFFFF",
            fg="#000000",
            relief="flat",
            bd=0,
            highlightthickness=2,
            highlightbackground="#632D0E",
            highlightcolor="#632D0E"
        )
        self.name_entry.place(
            x=550, y=395,
            anchor="center"
        )

        self.continue_button = tk.Button(
            self.frame,
            text="CONTINUE",
            font=("Trebuchet MS", 16, "bold"),
            bg="#FF0015",
            fg="white",
            activebackground="#FF0000",
            activeforeground="white",
            relief="flat",
            bd=0,
            width=12,
            height=2,
            cursor="hand2",
            command=self.open_game
        )
        self.continue_button.place(
            x=550, y=500,
            anchor="center"
        )

    def open_game(self):

        player_name = self.name_entry.get().strip()

        if not player_name:
            messagebox.showwarning(
                "Warning",
                "Please Enter Your Name!"
            )
            return

        self.player_name = player_name
        self.game_start_command()
