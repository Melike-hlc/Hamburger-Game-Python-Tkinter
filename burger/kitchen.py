import tkinter as tk
from PIL import Image, ImageTk

class KitchenMixin:

    def draw_kitchen_equipment(self):

        self.canvas.create_rectangle(
            870, 650, 1035, 740,
            fill="#BFC5C9",
            outline="#555555",
            width=3
        )

        for i in range(1, 3):
            self.canvas.create_line(
                870 + i * 165 / 3, 650,
                870 + i * 165 / 3, 740,
                fill="#555555",
                width=3
            )

        # AI SOS KISMI
        def rrect(x1, y1, x2, y2, r, **kw):
            pts = [
                x1 + r, y1, x2 - r, y1, x2, y1, x2, y1 + r,
                x2, y2 - r, x2, y2, x2 - r, y2, x1 + r, y2,
                x1, y2, x1, y2 - r, x1, y1 + r, x1, y1
            ]
            return self.canvas.create_polygon(pts, smooth=True, **kw)

        siseler = [
            ("#FFD000", "#F8B809", "#FCCA66"),
            ("#FF220A", "#C41A10", "#F7472F"),
            ("#F3EBE3", "#DCCFBF", "#FFFFFF")
        ]

        kontur = "#6B1A0F"
        y0 = 657

        for i, (ana, golge, parlak) in enumerate(siseler):
            cx = 870 + (i + 0.5) * 165 / 3

            self.canvas.create_polygon(
                cx - 3, y0,
                cx + 3, y0,
                cx + 7, y0 + 12,
                cx - 7, y0 + 12,
                fill=ana,
                outline=kontur,
                width=1
            )

            rrect(
                cx - 14, y0 + 11, cx + 14, y0 + 22, 3,
                fill=ana,
                outline=kontur,
                width=1
            )

            self.canvas.create_line(
                cx - 10, y0 + 15, cx - 4, y0 + 15,
                fill=parlak,
                width=2,
                capstyle="round"
            )

            rrect(
                cx - 17, y0 + 23, cx + 17, y0 + 76, 6,
                fill=ana,
                outline=kontur,
                width=1
            )

            rrect(
                cx + 10, y0 + 28, cx + 15, y0 + 73, 3,
                fill=golge,
                outline=""
            )

            rrect(
                cx - 13, y0 + 31, cx - 9, y0 + 60, 2,
                fill=parlak,
                outline=""
            )
        # AI sos bitiş


        self.canvas.create_rectangle(
            870, 657, 925, 735,
            fill="",
            outline="",
            tags="mustard"
        )
        self.canvas.create_rectangle(
            925, 657, 980, 735,
            fill="",
            outline="",
            tags="ketchup"
        )
        self.canvas.create_rectangle(
            980, 657, 1035, 735,
            fill="",
            outline="",
            tags="mayo"
        )


        self.canvas.create_polygon(
            700, 300,
            350, 300,
            350, 432,
            700, 432,
            fill="#423E3E",
            outline="#807777",
            width=8
        )

        for line_x in range(375, 681, 20):
            self.canvas.create_line(
                line_x, 304,
                line_x, 428,
                fill="#290404",
                width=3
            )
        self.grill_slots = [
            (394, 322), (494, 322), (594, 322),
            (394, 372), (494, 372), (594, 372)
        ]


        self.canvas.create_rectangle(
            26, 175, 254, 365,
            fill="#00FFFF",
            outline="#00FFFF",
            width=3
        )
        self.canvas.create_rectangle(
            34, 183, 246, 233,
            fill="#0A8383",
            outline="#0A8383",
            width=2
        )
        self.canvas.create_rectangle(
            34, 280, 246, 348,
            fill="#0A8383",
            outline="#0A8383",
            width=2
        )
        self.canvas.create_rectangle(
            34, 348, 246, 360,
            fill="#2E4A66",
            outline="#1A2E42",
            width=2
        )
        drink_button_colors = [
            ("#FF0404", "#C51306"),
            ("#FF6600", "#BD4B00"),
            ("#AA00FF", "#7818B4"),
            ("#00B7FF", "#0B5FAD"),
        ]


        filled_cup_files = [
            "images/cup_kola.png",
            "images/cup_fanta.png",
            "images/cup_gazoz.png",
            "images/cup_su.png"
        ]


        cup_center_y =  312.5

        self.filled_cup_images = []
        self.filled_cup_items = []
        self.drink_start_positions = {}
        self.drink_last_mouse = {}

        button_center_y = 205

        for button_index in range(len(drink_button_colors)):
            button_color = drink_button_colors[button_index][0]
            button_outline = drink_button_colors[button_index][1]
            button_center_x = 51.5 + button_index * 59


            self.canvas.create_rectangle(
                button_center_x - 15, button_center_y - 15,
                button_center_x + 15, button_center_y + 15,
                fill=button_color,
                outline=button_outline,
                width=2,
                tags=f"drink{button_index}"
            )
            self.canvas.tag_bind(
                f"drink{button_index}",
                "<Button-1>",
                lambda event, index=button_index: self.select_drink(index)
            )

            self.canvas.create_rectangle(
                button_center_x - 6, 235,
                button_center_x + 6, 254,
                fill="#C5D3DD",
                outline="#2B2B2B",
                width=2
            )

            self.canvas.create_rectangle(
                button_center_x - 3, 255,
                button_center_x + 3, 263,
                fill="#555555",
                outline="#2B2B2B",
                width=1
            )

            self.canvas.create_polygon(
                button_center_x - 13, 288,
                button_center_x + 13, 288,
                button_center_x + 9, 343,
                button_center_x - 9, 343,
                fill="#F5F5F5",
                outline="#9AA0A4",
                width=2
            )

            self.canvas.create_rectangle(
                button_center_x - 15, 282,
                button_center_x + 15, 288,
                fill="#FFFFFF",
                outline="#9AA0A4",
                width=2
            )


            pil_image = Image.open(
                filled_cup_files[button_index]
            ).convert("RGBA")

            scale = 0.15  
            new_width = int(pil_image.width * scale)
            new_height = int(pil_image.height * scale)

            pil_image = pil_image.resize(
                (new_width, new_height),
                Image.LANCZOS
            )

            tk_image = ImageTk.PhotoImage(pil_image)
            self.filled_cup_images.append(tk_image)

            cup_item = self.canvas.create_image(
                button_center_x,
                cup_center_y,
                image=tk_image,
                anchor="center",
                state="hidden"
            )

            self.filled_cup_items.append(cup_item)
            self.canvas.tag_bind(
                cup_item,
                "<Button-1>",
                lambda event, item=cup_item: self.start_drag_drink(event, item)
            )

            self.canvas.tag_bind(
                cup_item,
                "<B1-Motion>",
                lambda event, item=cup_item: self.drag_drink(event, item)
            )

            self.canvas.tag_bind(
                cup_item,
                "<ButtonRelease-1>",
                lambda event, item=cup_item: self.drop_drink(event, item)
            )


        self.canvas.create_rectangle(
            780, 300, 980, 430,
            fill="#383333",
            outline="#2C0606",
            width=4
        )

        self.canvas.create_polygon(
            785, 305,
            975, 305,
            970, 425,
            790, 425,
            fill="#493A24",
            outline="#201B17",
            width=3
        )

        self.canvas.create_polygon(
            790, 310,
            970, 310,
            970, 420,
            790, 420,
            fill="#cdcd00",
            outline="#A78A19",
            width=2
        )

  
        self.frying = False
        self.oil_potatoes = []
        fries_positions = [
            (800, 325, 830, 332, 0),
            (845, 320, 875, 327, 0),
            (895, 330, 925, 337, 0),
            (935, 320, 965, 327, 0),
            (810, 360, 840, 367, 0),
            (855, 350, 885, 357, 0),
            (905, 365, 935, 372, 0),
            (820, 390, 850, 397, 0),
            (870, 385, 900, 392, 0),
            (915, 400, 945, 407, 0),
            (795, 400, 825, 407, 0),
            (835, 340, 865, 347, 0),
            (885, 345, 915, 352, 0),
            (925, 350, 955, 357, 0),
            (850, 405, 880, 412, 0)
        ]

        for x1, y1, x2, y2, angle in fries_positions:
            potato_id = self.canvas.create_line(
                x1, y1,
                x2, y2,
                fill="#F4D58D",
                width=7,
                capstyle=tk.ROUND,
                state="hidden"
            )

            self.oil_potatoes.append(potato_id)

        bubble_positions = [
            (810, 340), (840, 370),
            (880, 345), (930, 375),
            (950, 340), (860, 400),
            (920, 405), (820, 395)
        ]

        for bubble_x, bubble_y in bubble_positions:
            self.canvas.create_oval(
                bubble_x, bubble_y,
                bubble_x + 7, bubble_y + 7,
                fill="#b1b119",
                outline="#C5A52B",
                width=1
            )


        self.fry_box_image = ImageTk.PhotoImage(
            Image.open("images/fry_box.png").resize((95, 95))
        )

        self.fry_box_items = []

        for x in [670, 730, 790]:
            item = self.canvas.create_image(
                x, 620,
                image=self.fry_box_image,
                anchor="center",
                state="hidden"
            )
            self.fry_box_items.append(item)

        self.fries_start_positions = {}
        self.fries_last_mouse = {}

        for item in self.fry_box_items:
            self.canvas.tag_bind(
                item,
                "<Button-1>",
                lambda event, box=item: self.start_drag_fries(event, box)
            )
            self.canvas.tag_bind(
                item,
                "<B1-Motion>",
                lambda event, box=item: self.drag_fries(event, box)
            )
            self.canvas.tag_bind(
                item,
                "<ButtonRelease-1>",
                lambda event, box=item: self.drop_fries(event, box)
            )


    def start_frying(self, event=None):
        if self.frying or any(
            self.canvas.itemcget(item, "state") == "normal"
            for item in self.fry_box_items
        ):
            return
        self.frying = True
        for potato_id in self.oil_potatoes:
            self.canvas.itemconfig(potato_id, state="normal")
        self.window.after(5000, self.finish_frying)

    def finish_frying(self):
        for potato_id in self.oil_potatoes:
            self.canvas.itemconfig(potato_id, state="hidden")
        original_positions = [(670, 620), (730, 620), (790, 620)]
        for item, position in zip(self.fry_box_items, original_positions):
            self.canvas.coords(item, *position)
            self.canvas.itemconfig(item, state="normal")
        self.frying = False

    def start_drag_fries(self, event, box):
        self.fries_start_positions[box] = self.canvas.coords(box)
        self.fries_last_mouse[box] = (event.x, event.y)


    def drag_fries(self, event, box):
        last_x, last_y = self.fries_last_mouse[box]

        dx = event.x - last_x
        dy = event.y - last_y

        self.canvas.move(box, dx, dy)
        self.canvas.tag_raise(box)
        self.fries_last_mouse[box] = (event.x, event.y)


    def drop_fries(self, event, box):

        order_positions = [
            (250, 25, 395, 140),
            (410, 25, 555, 140),
            (570, 25, 715, 140),
            (730, 25, 875, 140)
        ]

        dropped_on_order = False

        for x1, y1, x2, y2 in order_positions:

            if x1 <= event.x <= x2 and y1 <= event.y <= y2:

                dropped_on_order = True

                self.canvas.itemconfig(box, state="hidden")

                break

        if not dropped_on_order:

            self.canvas.coords(
                box,
                *self.fries_start_positions[box]
            )

    def select_drink(self, index):

        self.canvas.itemconfig(
            self.filled_cup_items[index],
            state="normal"
        )

    def start_drag_drink(self, event, cup):
        self.drink_start_positions[cup] = self.canvas.coords(cup)
        self.drink_last_mouse[cup] = (event.x, event.y)

    def drag_drink(self, event, cup):
        last_x, last_y = self.drink_last_mouse[cup]

        self.canvas.move(cup, event.x - last_x, event.y - last_y)
        self.canvas.tag_raise(cup)
        self.drink_last_mouse[cup] = (event.x, event.y)

    def drop_drink(self, event, cup):
        orders = [
            (250, 25, 395, 140),
            (410, 25, 555, 140),
            (570, 25, 715, 140),
            (730, 25, 875, 140)
        ]

        for x1, y1, x2, y2 in orders:
            if x1 <= event.x <= x2 and y1 <= event.y <= y2:
                self.canvas.itemconfig(cup, state="hidden")
                return

            self.canvas.coords(cup, *self.drink_start_positions[cup])