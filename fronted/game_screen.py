import tkinter as tk
from PIL import Image, ImageTk
import logic
from ingredients import IngredientsMixin
from patty import PattyMixin
from kitchen import KitchenMixin

TICK_MS = int(logic.DT * 1000)


ORDER_ICON_FILES = {
    "bottom_bun": "images/bun_bottom.png",
    "patty": "images/patty_cooked.png",
    "cheese": "images/cheese.png",
    "lettuce": "images/lettuce.png",
    "top_bun": "images/bun_top.png",
    "fries": "images/fry_box.png",
    "cola": "images/cup_kola.png",
    "fanta": "images/cup_fanta.png",
    "soda": "images/cup_gazoz.png",
    "water": "images/cup_su.png",
    "tomato": "images/tomato.png",
    "pickle": "images/pickle.png",
    "onion": "images/onion.png",
    "ketchup": "images/sauce_ketchup_layer.png",
    "mayo": "images/sauce_mayo_layer.png",
    "mustard": "images/sauce_mustard_layer.png",
}


class GameScreen(IngredientsMixin, PattyMixin, KitchenMixin):


    ORDER_BOXES = [
        (250, 25, 395, 140),
        (410, 25, 555, 140),
        (570, 25, 715, 140),
        (730, 25, 875, 140)
    ]
    TRASH_ZONE = (10, 600, 95, 730)
    BURGER_ZONE = (340, 560, 560, 740)

    def create_game_screen(self, window, on_game_over=None):
        self.window = window
        self.on_game_over = on_game_over
        self.running = True
        self.loop_id = None
        self.fry_after_id = None
        self.order_number = 0
        self.order_bars = []
        self.order_titles = []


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

        for x, y, _x2, _y2 in self.ORDER_BOXES:
            self.order_number += 1

            self.canvas.create_rectangle(
                x, y, x + 145, y + 115,
                fill="#F1E2ED",
                outline="#FF00B3",
                width=3
            )

            self.order_titles.append(self.canvas.create_text(
                x + 72, y + 18,
                text=f"ORDER {self.order_number}",
                font=("Arial", 14, "bold"),
                fill="#70452E"
            ))

            self.canvas.create_rectangle(
                x + 10, y + 95,
                x + 135, y + 105,
                fill="#D6C8B5",
                outline=""
            )

            self.order_bars.append(self.canvas.create_rectangle(
                x + 10, y + 95,
                x + 135, y + 105,
                fill="#3CFF00",
                outline=""
            ))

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

        self.time_text = self.canvas.create_text(
            20, 85,
            text="Time: 00:00",
            anchor="w",
            fill="#5A2E0E",
            font=("Arial", 12, "bold")
        )

        self.order_keys = [None] * len(self.ORDER_BOXES)
        self.load_order_icons()
        self.refresh_screen()
        self.loop_id = self.window.after(TICK_MS, self.game_loop)


    def find_order_at(self, x, y):
        for index, zone in enumerate(self.ORDER_BOXES):
            if self.in_zone(x, y, zone):
                return index
        return None

    def in_zone(self, x, y, zone):
        x1, y1, x2, y2 = zone
        return x1 <= x <= x2 and y1 <= y <= y2

    def load_order_icons(self):
        self.order_icons = {}  
        self.stack_icons = {}  
        for name, path in ORDER_ICON_FILES.items():
            image = Image.open(path).convert("RGBA")
            small = image.copy()
            image.thumbnail((30, 26))
            small.thumbnail((50, 18))
            self.order_icons[name] = ImageTk.PhotoImage(image)
            self.stack_icons[name] = ImageTk.PhotoImage(small)


    def game_loop(self):
        if not self.running:
            return

        logic.update_game(logic.DT)
        self.refresh_screen()

        if logic.game_over:
            self.running = False
            if self.on_game_over:
                self.on_game_over(logic.get_session_summary())
            return

        self.loop_id = self.window.after(TICK_MS, self.game_loop)

    def stop(self):
        self.running = False
        for after_id in (self.loop_id, self.fry_after_id):
            if after_id:
                self.window.after_cancel(after_id)

    def refresh_screen(self):
        self.draw_orders()
        self.draw_hud()
        self.update_grill()

    def draw_hud(self):
        self.canvas.itemconfig(self.score_text, text="Score: $%d" % logic.score)
        if logic.GAME_DURATION:
            shown = max(logic.GAME_DURATION - logic.game_time, 0)
            label = "Time left"
        else:
            shown = logic.game_time
            label = "Time"
        minutes, seconds = divmod(int(shown), 60)
        self.canvas.itemconfig(self.time_text, text="%s: %02d:%02d" % (label, minutes, seconds))
        for i in range(3):
            state = "normal" if i < logic.lives else "hidden"
            self.canvas.itemconfig("heart%d" % i, state=state)

    def draw_orders(self):
        for index, (x, y, _x2, _y2) in enumerate(self.ORDER_BOXES):
            order = logic.orders[index]
            self.canvas.itemconfig(
                self.order_titles[index],
                text="ORDER %d" % order["number"]
            )
            
            items = tuple(order["remaining"])
            if items != self.order_keys[index]:
                self.order_keys[index] = items
                tag = "order_icons%d" % index
                self.canvas.delete(tag)
                burger = [i for i in items if i != "fries" and i not in logic.DRINK_ITEMS]
                sides = [i for i in items if i == "fries" or i in logic.DRINK_ITEMS]

               
                for n, name in enumerate(burger):
                    if name in self.stack_icons:
                        self.canvas.create_image(
                            x + 45, y + 84 - n * 10,
                            image=self.stack_icons[name],
                            tags=tag
                        )

                for n, name in enumerate(sides):
                    if name in self.order_icons:
                        self.canvas.create_image(
                            x + 112, y + 52 + n * 28,
                            image=self.order_icons[name],
                            tags=tag
                        )


            ratio = max(order["time_left"], 0) / order["total_time"]
            if ratio > 0.5:
                color = "#3CFF00"
            elif ratio > 0.25:
                color = "#FFB000"
            else:
                color = "#FF2A2A"
            self.canvas.coords(
                self.order_bars[index],
                x + 10, y + 95,
                x + 10 + 125 * ratio, y + 105
            )
            self.canvas.itemconfig(self.order_bars[index], fill=color)

            self.canvas.delete("order_time%d" % index)
            self.canvas.create_text(
                x + 72, y + 100,
                text="%ds" % max(int(order["time_left"]), 0),
                font=("Arial", 8, "bold"),
                fill="#222222",
                tags="order_time%d" % index
            )
