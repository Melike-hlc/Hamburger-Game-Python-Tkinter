import tkinter as tk
from PIL import Image, ImageTk
import logic

class IngredientsMixin:
    def draw_ingredients(self):

        self.bun_bottom_image = self.resize_image("images/bun_bottom.png")
        self.bun_top_image = self.resize_image("images/bun_top.png")
        self.lettuce_image = self.resize_image("images/lettuce.png")
        self.tomato_image = self.resize_image("images/tomato.png")
        self.cheese_image = self.resize_image("images/cheese.png")
        self.patty_raw_image = self.resize_image("images/patty_raw.png")
        self.patty_cooked_image = self.resize_image("images/patty_cooked.png")
        self.patty_burnt_image = self.resize_image("images/patty_burnt.png")
        self.pickle_image = self.resize_image("images/pickle.png")
        self.onion_image = self.resize_image("images/onion.png")
        self.sauce_ketchup_layer_image = self.resize_image("images/sauce_ketchup_layer.png")
        self.sauce_mayo_layer_image = self.resize_image("images/sauce_mayo_layer.png")
        self.sauce_mustard_layer_image = self.resize_image("images/sauce_mustard_layer.png")

        self.burger_items = []
        self.dragged_burger = False
        self.burger_drag_start = (0, 0)
        self.burger_original_positions = []

        # Malzeme başlangıç
        bun_positions = [
            (52, 465),
            (117, 465),
            (52, 502),
            (117, 502)
        ]
        for x, y in bun_positions:
            self.canvas.create_oval(
                x, y + 15, x + 63, y + 40,
                fill="#A9652D",
                outline="#75431F",
                width=2
            )
            self.canvas.create_oval(
                x, y, x + 63, y + 35,
                fill="#D9953F",
                outline="#985C27",
                width=2,
                tags="bun"
            )
            self.canvas.create_arc(
                x + 5, y + 3, x + 58, y + 31,
                start=20,
                extent=140,
                style="arc",
                outline="#FFD98A",
                width=2
            )
            sesame_positions = [
                (x + 15, y + 12),
                (x + 29, y + 7),
                (x + 44, y + 12),
                (x + 22, y + 23),
                (x + 40, y + 23)
            ]
            for sx, sy in sesame_positions:
                self.canvas.create_oval(
                    sx, sy, sx + 4, sy + 2,
                    fill="#FFF0C2",
                    outline="#D6A45B"
                )

        tomato_positions = [
            (320, 465),
            (355, 465),
            (390, 465),
            (320, 495),
            (355, 495),
            (390, 495)
        ]
        for x, y in tomato_positions:
            self.canvas.create_oval(
                x, y, x + 60, y + 40,
                fill="#D1002A",
                outline="#85001B",
                width=2
            )
            self.canvas.create_oval(
                x + 5, y + 4, x + 55, y + 36,
                fill="#F32643",
                outline="#E31332",
                width=2
            )
        top_positions = [
            (325, 480),
            (355, 480),
            (385, 480)
        ]

        for x, y in top_positions:

            self.canvas.create_oval(
                x, y, x + 60, y + 40,
                fill="#B90025",
                outline="#85001B",
                width=2
            )

            self.canvas.create_oval(
                x + 5, y + 4, x + 55, y + 36,
                fill="#F32643",
                outline="#E31332",
                width=1
            )

            for angle in (0, 120, 240):
                self.canvas.create_arc(
                    x + 5, y + 4, x + 55, y + 36,
                    start=angle,
                    extent=110,
                    style=tk.PIESLICE,
                    fill="#FF665F",
                    outline="#B90025",
                    width=1
                )

            self.canvas.create_oval(
                x + 26, y + 16,
                x + 34, y + 24,
                fill="#B90025",
                outline="#B90025",
                width=4
            )
            self.canvas.create_rectangle(
                320, 455, 450, 545,
                fill="",
                outline="",
                tags="tomato"
            )


        for offset in (-15, 15):
            self.canvas.create_polygon(
                249 + offset, 540,
                235 + offset, 527, 222 + offset, 510,
                210 + offset, 508, 202 + offset, 499,
                203 + offset, 486, 214 + offset, 479,
                216 + offset, 466, 229 + offset, 460,
                243 + offset, 464, 251 + offset, 477,
                251 + offset, 540,
                smooth=True,
                fill="#87E648",
                outline="#285D25",
                width=3
            )
            self.canvas.create_polygon(
                251 + offset, 540,
                265 + offset, 527, 279 + offset, 510,
                291 + offset, 508, 299 + offset, 499,
                298 + offset, 486, 287 + offset, 479,
                285 + offset, 466, 272 + offset, 460,
                258 + offset, 464, 251 + offset, 477,
                251 + offset, 540,
                smooth=True,
                fill="#87E648",
                outline="#285D25",
                width=3
            )

            self.canvas.create_polygon(
                249 + offset, 540,
                238 + offset, 526, 230 + offset, 515,
                222 + offset, 512, 221 + offset, 501,
                226 + offset, 493, 223 + offset, 482,
                230 + offset, 471, 241 + offset, 468,
                245 + offset, 457, 256 + offset, 454,
                267 + offset, 457, 271 + offset, 468,
                282 + offset, 471, 289 + offset, 482,
                286 + offset, 493, 291 + offset, 501,
                290 + offset, 512, 282 + offset, 515,
                274 + offset, 526, 253 + offset, 540,
                smooth=True,
                fill="#87E648",
                outline="#285D25",
                width=3
            )

            self.canvas.create_line(
                251 + offset, 537,
                251 + offset, 515,
                251 + offset, 492,
                251 + offset, 470,
                fill="#285D25",
                width=3,
                smooth=True
            )

            self.canvas.create_line(
                251 + offset, 510,
                239 + offset, 500,
                232 + offset, 490,
                fill="#285D25",
                width=2,
                smooth=True
            )

            self.canvas.create_line(
                251 + offset, 495,
                239 + offset, 485,
                234 + offset, 477,
                fill="#285D25",
                width=2,
                smooth=True
            )

            self.canvas.create_line(
                251 + offset, 525,
                237 + offset, 516,
                230 + offset, 506,
                fill="#285D25",
                width=2,
                smooth=True
            )

            self.canvas.create_line(
                251 + offset, 510,
                263 + offset, 500,
                270 + offset, 490,
                fill="#285D25",
                width=2,
                smooth=True
            )

            self.canvas.create_line(
                251 + offset, 495,
                263 + offset, 485,
                268 + offset, 477,
                fill="#285D25",
                width=2,
                smooth=True
            )

            self.canvas.create_line(
                251 + offset, 525,
                265 + offset, 516,
                272 + offset, 506,
                fill="#285D25",
                width=2,
                smooth=True
            )
            self.canvas.create_rectangle(
                190, 450, 310, 545,
                fill="",
                outline="",
                tags="lettuce"
            )


        pickle_positions = [
            (462, 462), (500, 462), (538, 462),
            (462, 490), (500, 490), (538, 490),
            (462, 518), (500, 518), (538, 518)
        ]

        for x, y in pickle_positions:
            self.canvas.create_oval(
                x, y, x + 38, y + 28,
                fill="#518827",
                outline="#284B13",
                width=2
            )
            self.canvas.create_oval(
                x + 3, y + 3, x + 35, y + 25,
                fill="#ABC770",
                outline="#6F8A44",
                width=1
            )
        pickle_top_positions = [
            (462, 476), (498, 476), (534, 476),
            (462, 504), (498, 504), (534, 504)
        ]

        for x, y in pickle_top_positions:

            self.canvas.create_oval(
                x, y, x + 38, y + 28,
                fill="#3E7415",
                outline="#2F5518",
                width=2
            )
            self.canvas.create_oval(
                x + 3, y + 3, x + 35, y + 25,
                fill="#A8C95E",
                outline="#7FA83F",
                width=1
            )
            self.canvas.create_oval(
                x + 11, y + 7, x + 27, y + 21,
                fill="#D8E8A0",
                outline="#7FA83F",
                width=1
            )
            for sx, sy in [(x + 14, y + 12), (x + 18, y + 10),
                           (x + 22, y + 12), (x + 16, y + 16),
                           (x + 20, y + 16)]:
                self.canvas.create_oval(
                    sx, sy, sx + 3, sy + 3,
                    fill="#F4F1C8",
                    outline="#9BB85A"
                )

            self.canvas.create_rectangle(
                462, 455, 576, 545,
                fill="",
                outline="",
                tags="pickle"
            )


        onion_positions = [
            (597, 462), (635, 462), (673, 462),
            (597, 490), (635, 490), (673, 490),
            (597, 518), (635, 518), (673, 518)
        ]

        for x, y in onion_positions:

            self.canvas.create_oval(
                x + 3, y + 3, x + 35, y + 25,
                fill="",
                outline="#BD6BD1",
                width=7
            )

            self.canvas.create_oval(
                x, y, x + 38, y + 28,
                fill="",
                outline="#480F53",
                width=3
            )

            self.canvas.create_oval(
                x + 6, y + 6, x + 32, y + 22,
                fill="",
                outline="#A1329C",
                width=1.5
            )

        onion_top_positions = [
            (597, 476), (635, 476), (673, 476),
            (597, 504), (635, 504), (673, 504)
        ]

        for x, y in onion_top_positions:

            self.canvas.create_oval(
                x + 3, y + 3, x + 35, y + 25,
                fill="",
                outline="#BD6BD1",
                width=7
            )

            self.canvas.create_oval(
                x, y, x + 38, y + 28,
                fill="",
                outline="#480F53",
                width=3
            )

            self.canvas.create_oval(
                x + 6, y + 6, x + 32, y + 22,
                fill="",
                outline="#A1329C",
                width=1.5
            )

            self.canvas.create_arc(
                x + 4, y + 4, x + 34, y + 24,
                start=30,
                extent=100,
                style="arc",
                outline="#BB99CC",
                width=2
            )
            self.canvas.create_rectangle(
                597, 455, 711, 545,
                fill="",
                outline="",
                tags="onion"
            )


        cheese_positions = [
            (723, 458), (758, 458), (793, 458),
            (723, 501), (758, 501), (793, 501)
        ]

        for x, y in cheese_positions:

            self.canvas.create_polygon(
                x + 28.5, y,
                x + 57, y + 21.5,
                x + 28.5, y + 43,
                x, y + 21.5,
                fill="#FFD12F",
                outline="#D99A0B",
                width=2
            )
            self.canvas.create_polygon(
                x + 28.5, y + 7,
                x + 47, y + 21.5,
                x + 28.5, y + 36,
                x + 10, y + 21.5,
                fill="#FFE45C",
                outline="#FFF09A",
                width=1
            )
        cheese_top_positions = [
            (741, 479), (776, 479)
        ]

        for x, y in cheese_top_positions:

            self.canvas.create_polygon(
                x + 28.5, y,
                x + 57, y + 21.5,
                x + 28.5, y + 43,
                x, y + 21.5,
                fill="#FFD12F",
                outline="#D99A0B",
                width=2
            )
            self.canvas.create_polygon(
                x + 28.5, y + 7,
                x + 47, y + 21.5,
                x + 28.5, y + 36,
                x + 10, y + 21.5,
                fill="#FFE45C",
                outline="#FFF09A",
                width=1
            )
            self.canvas.create_rectangle(
                723, 455, 850, 545,
                fill="",
                outline="",
                tags="cheese"
            )


        self.canvas.create_oval(
            1000, 385, 1080, 430,
            fill="#C99A4A",
            outline="#86652C",
            width=2,
            tags="raw_potato"
        )

        self.canvas.create_oval(
            1015, 385, 1095, 430,
            fill="#C99A4A",
            outline="#86652C",
            width=2,
            tags="raw_potato"
        )
        self.canvas.create_oval(1020, 398, 1025, 403, fill="#B1863C", outline="")
        self.canvas.create_oval(1040, 408, 1045, 413, fill="#B1863C", outline="")
        self.canvas.create_oval(1060, 395, 1065, 400, fill="#B1863C", outline="")
        self.canvas.create_oval(1030, 415, 1035, 420, fill="#B1863C", outline="")
        self.canvas.create_oval(1050, 400, 1055, 405, fill="#B1863C", outline="")
        self.canvas.create_oval(1070, 412, 1075, 417, fill="#B1863C", outline="")

        self.canvas.tag_bind(
            "raw_potato",
            "<Button-1>",
            self.start_frying
        )
        self.canvas.tag_bind(
            "bun",
            "<Button-1>",
            self.add_bun
        )
        self.canvas.tag_bind(
            "lettuce",
            "<Button-1>",
            lambda event: self.add_burger_item("lettuce", self.lettuce_image)
        )
        self.canvas.tag_bind(
            "cheese",
            "<Button-1>",
            lambda event: self.add_burger_item("cheese", self.cheese_image)
        )
        self.canvas.tag_bind("tomato", "<Button-1>",
            lambda event: self.add_burger_item("tomato", self.tomato_image))
        self.canvas.tag_bind("pickle", "<Button-1>",
            lambda event: self.add_burger_item("pickle", self.pickle_image))
        self.canvas.tag_bind("onion", "<Button-1>",
            lambda event: self.add_burger_item("onion", self.onion_image))
        self.canvas.tag_bind("ketchup", "<Button-1>",
            lambda event: self.add_burger_item("ketchup", self.sauce_ketchup_layer_image))
        self.canvas.tag_bind("mayo", "<Button-1>",
            lambda event: self.add_burger_item("mayo", self.sauce_mayo_layer_image))
        self.canvas.tag_bind("mustard", "<Button-1>",
            lambda event: self.add_burger_item("mustard", self.sauce_mustard_layer_image))
        # Malzeme bitiş

    def add_bun(self, event=None):
        
        if not logic.plate_items:
            self.add_burger_item("bottom_bun", self.bun_bottom_image)
        else:
            self.add_burger_item("top_bun", self.bun_top_image)

    def resize_image(self, path, scale=0.22):
        image = Image.open(path)

        new_width = int(image.width * scale)
        new_height = int(image.height * scale)

        return ImageTk.PhotoImage(
            image.resize((new_width, new_height))
        )

    def add_burger_item(self, item_name, image):
    
        if not logic.add_to_plate(item_name):
            return False

        if not self.burger_items:
            y = 670
        else:
            previous_y = self.canvas.coords(self.burger_items[-1])[1]
            y = previous_y - (24 if item_name == "top_bun" else 18)

        item = self.canvas.create_image(450, y, image=image)

        self.burger_items.append(item)
        self.canvas.tag_bind(item, "<Button-1>", self.start_drag_burger)
        self.canvas.tag_bind(item, "<B1-Motion>", self.drag_burger)
        self.canvas.tag_bind(item, "<ButtonRelease-1>", self.stop_drag_burger)
        return True

    def start_drag_burger(self, event):
        if not self.burger_items:
            return
        self.dragged_burger = True
        self.burger_drag_start = (event.x, event.y)
        self.burger_original_positions = []
        for item in self.burger_items:
            self.burger_original_positions.append(
                self.canvas.coords(item)
            )

    def drag_burger(self, event):
        if not self.dragged_burger:
            return
        dx = event.x - self.burger_drag_start[0]
        dy = event.y - self.burger_drag_start[1]
        for index, item in enumerate(self.burger_items):
            original_x, original_y = self.burger_original_positions[index]
            self.canvas.coords(item, original_x + dx, original_y + dy)
            self.canvas.tag_raise(item)

    def stop_drag_burger(self, event):
        if not self.dragged_burger:
            return
        self.dragged_burger = False

        
        if self.in_zone(event.x, event.y, self.TRASH_ZONE):
            logic.clear_plate()
            self.clear_burger()
            return

        
        order_index = self.find_order_at(event.x, event.y)
        if order_index is not None:
            logic.deliver_plate(order_index)
            self.clear_burger()
            return

        for item, position in zip(self.burger_items, self.burger_original_positions):
            self.canvas.coords(item, *position)

    def clear_burger(self):
        for item in self.burger_items:
            self.canvas.delete(item)
        self.burger_items.clear()
        self.burger_original_positions = []