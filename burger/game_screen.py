import tkinter as tk
from PIL import Image, ImageTk
from ingredients import IngredientsMixin
from patty import PattyMixin
from kitchen import KitchenMixin

class GameScreen(IngredientsMixin, PattyMixin, KitchenMixin):

    def create_game_screen(self, window):
        self.window = window
        self.order_number = 0


        self.frame = tk.Frame(
            self.window,
            bg="#F5C99B"
        )
        self.frame.pack(fill="both", expand=True)

        self.canvas = tk.Canvas(
            self.frame,
            width=1100,
            height=750,
            bg="#F5C99B",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        self.canvas.create_rectangle(
            0, 0, 1100, 750,
            fill="#E8C39E",
            outline=""
        )
        self.canvas.create_rectangle(
            0, 0, 1100, 510,
            fill="#F6D6A8",
            outline=""
        )
        for y in range(50, 510, 50):
            self.canvas.create_line(
                0, y, 1100, y,
                fill="#E9BC85",
                width=2
            )
        for y in range(0, 510, 50):
            offset = 60 if (y // 50) % 2 else 0
            for x in range(0, 1100, 120):
                self.canvas.create_line(
                    x + offset, y,
                    x + offset, min(y + 50, 510),
                    fill="#E9BC85",
                    width=2
                )

        self.canvas.create_rectangle(
            0, 450, 1100, 750,
            fill="#9e4c11",
            outline="#9b4b13",
            width=4
        )
        self.canvas.create_rectangle(
            0, 300, 1100, 450,
            fill="#9e4c11",
            outline="#9b4b13",
            width=4
        )
        self.canvas.create_rectangle(
            -10, 450, 1150, 435,
            fill="#bd601f",
            outline="#f1995a",
            width=4
        )

        self.canvas.create_rectangle(
            48, 455, 852, 550,
            fill="#BFC5C9",
            outline="#555555",
            width=3
        )
        for x in range(1, 6):
            self.canvas.create_line(
                50 + x * (805 / 6), 455,
                50 + x * (805 / 6), 550,
                fill="#555555",
                width=3
            )

        self.draw_ingredients()
        self.draw_patties()
        self.draw_kitchen_equipment()

        order_positions = [
            (250, 25),
            (410, 25),
            (570, 25),
            (730, 25)
        ]
        for x, y in order_positions:
            self.order_number += 1

            self.canvas.create_rectangle(
                x, y, x + 145, y + 115,
                fill="#F1E2ED",
                outline="#FF00B3",
                width=3
            )

            self.canvas.create_text(
                x + 72, y + 18,
                text=f"ORDER {self.order_number}",
                font=("Arial", 14, "bold"),
                fill="#70452E"
            )

            self.canvas.create_rectangle(
                x + 10, y + 95,
                x + 135, y + 105,
                fill="#D6C8B5",
                outline=""
            )

            self.canvas.create_rectangle(
                x + 10, y + 95,
                x + 135, y + 105,
                fill="#3CFF00",
                outline=""
            )

        self.canvas.create_rectangle(
            20, 15, 200, 65,
            fill="#FEFFD6",
            outline="#7A4A1E",
            width=3
        )
        self.canvas.create_polygon(
            47, 23,
            51, 34,
            63, 35,
            54, 42,
            57, 54,
            47, 47,
            37, 54,
            40, 42,
            31, 35,
            43, 34,
            fill="#FFD900",
            outline="#FFBB00",
            width=2
        )

        self.score_text = self.canvas.create_text(
            75, 40,
            text="Score: $0",
            anchor="w",
            fill="#5A2E0E",
            font=("Arial", 14, "bold")
        )

        self.canvas.create_rectangle(
            930, 15, 1090, 65,
            fill="#FFF3D6",
            outline="#7A4A1E",
            width=3
        )

        self.canvas.create_text(
            940, 40,
            text="LIVES:",
            anchor="w",
            fill="#5A2E0E",
            font=("Arial", 12, "bold")
        )


        for heart_index in range(3):
            heart_x = 1015 + heart_index * 28
            heart_y = 40
            self.canvas.create_oval(
                heart_x - 10, heart_y - 10,
                heart_x, heart_y + 2,
                fill="#FF0000",
                outline="#FF0000",
                width=1,
                tags=f"heart{heart_index}"
            )
            self.canvas.create_oval(
                heart_x, heart_y - 10,
                heart_x + 10, heart_y + 2,
                fill="#FF0000",
                outline="#FF0000",
                width=1,
                tags=f"heart{heart_index}"
            )
            self.canvas.create_polygon(
                heart_x - 10, heart_y - 3,
                heart_x + 10, heart_y - 3,
                heart_x, heart_y + 12,
                fill="#FF0000",
                outline="#FF0000",
                tags=f"heart{heart_index}"
            )

        self.canvas.create_rectangle(
            15, 610, 90, 730,
            fill="#181818",
            outline="#000000",
            width=3
        )
        self.canvas.create_rectangle(
            10, 600, 95, 615,
            fill="#303030",
            outline="#000000",
            width=2
        )