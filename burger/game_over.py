import tkinter as tk
from PIL import Image, ImageTk
import analytics
import data_store
from stats_window import open_stats_window

class GameOverScreen:

    def create_game_over_screen(
        self,
        window,
        session_summary,
        restart_command=None,
        exit_command=None,
        menu_command=None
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

        player = session_summary.get("player", "Player")
        player_score = session_summary.get("score", 0)
        total_orders = session_summary.get("orders_completed", 0)
  
        game_id = data_store.save_session(session_summary)
        overview = analytics.get_overview(player)
        leaderboard = analytics.get_leaderboard(5)
        best_score = max(overview["best_score"], player_score)

        trend_names = {
            "improving": "Improving",
            "declining": "Declining",
            "flat": "Stable",
            "not_enough_data": "Not enough data",
        }

        self.canvas.create_text(
            320, 340,
            text=str(player_score),
            font=("Arial", 50, "bold"),
            fill="#2C0F06"
        )
        lines = [
            (395, 19, f"Completed Orders:    {total_orders}"),
            (430, 19, f"Best Score:    {best_score}"),
            (468, 15, f"Accuracy:    {overview['accuracy_percent']}%"),
            (497, 15, f"Average Score:    {overview['average_score']}"),
            (526, 15, f"Trend:    {trend_names[overview['trend_text']]}"),
        ]
        for y, size, text in lines:
            self.canvas.create_text(
                300, y,
                text=text,
                font=("Arial", size, "bold"),
                fill="#3F1F10"
            )

        if game_id is None:
            self.canvas.create_text(
                300, 548,
                text="Could not save the result (is scores.csv open?)",
                font=("Arial", 11, "bold"),
                fill="#B00020"
            )

        if leaderboard:
            for index, (_rank, name, score, _date) in enumerate(leaderboard):
                y = 340 + index * 44
                mine = name.lower() == player.lower()
                self.canvas.create_rectangle(
                    585, y - 18, 1000, y + 18,
                    fill="#FFD27A" if mine else ("#FFE9C7" if index % 2 == 0 else "#FFF3DD"),
                    outline="#E8B778"
                )
                self.canvas.create_text(610, y, text=str(index + 1), anchor="w",
                                        font=("Arial", 18, "bold"), fill="#D2560A")
                self.canvas.create_text(660, y, text=name, anchor="w",
                                        font=("Arial", 17, "bold"), fill="#3F1F10")
                self.canvas.create_text(975, y, text=str(score), anchor="e",
                                        font=("Arial", 18, "bold"), fill="#3F1F10")
        else:
            self.canvas.create_text(
                790, 400,
                text="No player records yet",
                font=("Arial", 16, "bold"),
                fill="#3F1F10"
            )

        self.stats_button = tk.Button(
            self.frame,
            text="STATS",
            font=("Arial", 16, "bold"),
            bg="#1E6FD9",
            fg="white",
            activebackground="#0F3F7F",
            activeforeground="white",
            relief="raised",
            bd=4,
            cursor="hand2",
            command=lambda: open_stats_window(self.window, player, game_id)
        )
        self.canvas.create_window(
            265, 665,
            window=self.stats_button,
            width=180,
            height=50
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
            835, 665,
            window=self.exit_button,
            width=180,
            height=50
        )

        self.menu_button = tk.Button(
            self.frame,
            text="NEW PLAYER",
            font=("Arial", 16, "bold"),
            bg="#2E8B57",
            fg="white",
            activebackground="#1D5C3A",
            activeforeground="white",
            relief="raised",
            bd=4,
            cursor="hand2",
            command=menu_command
        )
        self.canvas.create_window(
            645, 665,
            window=self.menu_button,
            width=180,
            height=50
        )
