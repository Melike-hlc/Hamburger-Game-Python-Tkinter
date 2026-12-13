import tkinter as tk
from PIL import Image, ImageTk

class GameOverScreen:

    def create_game_over_screen(
        self,
        window,
        session_summary,
        restart_command=None,
        exit_command=None
    ):
        self.window = window

        self.frame = tk.Frame(
            self.window,
            width=1100,
            height=750
        )
        self.frame.pack(fill="both", expand=True)

        self.background_image = Image.open(
            "images/game_over_bg.png"
        )
        self.background_image = self.background_image.resize(
            (1100, 750),
            Image.Resampling.LANCZOS
        )
        self.background_photo = ImageTk.PhotoImage(
            self.background_image
        )

        self.canvas = tk.Canvas(
            self.frame,
            width=1100,
            height=750,
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.canvas.create_image(
            0, 0,
            image=self.background_photo,
            anchor="nw"
        )

        player_score = session_summary.get("score", 0)
        total_orders = session_summary.get("orders_completed", 0)
        best_score = player_score
       
        try:
            from data.analytics import get_leaderboard
            leaderboard = get_leaderboard(limit=100)

            for player in leaderboard:
                if player.get("player") == session_summary.get("player"):
                    best_score = max(best_score, player.get("score", 0))

        except (ImportError, AttributeError):
            leaderboard = []

        try:
            from data.data_store import save_session
            save_session(session_summary)
        except ImportError:
            pass


        self.canvas.create_text(
            320, 340,
            text=str(player_score),
            font=("Arial", 50, "bold"),
            fill="#2C0F06"
        )
        self.canvas.create_text(
            300, 420,
            text=f"Completed Orders:    {total_orders}",
            font=("Arial", 20, "bold"),
            fill="#3F1F10"
        )
        self.canvas.create_text(
            300, 480,
            text=f"Best Score:    {best_score}",
            font=("Arial", 20, "bold"),
            fill="#3F1F10"
        )


        try:
            from data.analytics import get_leaderboard
            leaderboard = get_leaderboard(limit=5)
        except ImportError:
            leaderboard = []

        if leaderboard:

            for index, player in enumerate(leaderboard):

                player_name = player.get("player", "Player")
                player_score = player.get("score", 0)

                self.canvas.create_text(
                    755, 355 + index * 45,
                    text=f"{index + 1}.  {player_name}  -  {player_score}",
                    font=("Arial", 17, "bold"),
                    fill="white"
                )

        else:

            self.canvas.create_text(
                790, 400,
                text="No player records yet",
                font=("Arial", 16, "bold" ),
                fill="#3F1F10"
            )

        self.restart_button = tk.Button(
            self.frame,
            text="RESTART",
            font=("Arial", 16, "bold"),
            bg="#E32636",
            fg="white",
            activebackground="#780D16",
            activeforeground="white",
            relief="raised",
            bd=4,
            highlightthickness=2,
            highlightbackground="#4A2415",
            cursor="hand2",
            command=restart_command,
        )

        self.canvas.create_window(
            455, 665,
            window=self.restart_button,
            width=180,
            height=50
        )

        self.exit_button = tk.Button(
            self.frame,
            text="EXIT",
            font=("Arial", 16, "bold"),
            bg="#1F1C1C",
            fg="white",
            activebackground="#000000",
            activeforeground="white",
            relief="raised",
            bd=4,
            highlightthickness=2,
            highlightbackground="#050302",
            cursor="hand2",
            command=exit_command if exit_command else self.window.destroy
        )

        self.canvas.create_window(
            645, 665,
            window=self.exit_button,
            width=180,
            height=50
        )
