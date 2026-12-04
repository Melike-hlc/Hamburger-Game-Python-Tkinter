from PIL import Image, ImageTk
class PattyMixin:

    def draw_patties(self):
        self.patty_raw_image = self.resize_image("images/patty_raw.png", 0.2)
        self.patty_cooked_image = self.resize_image("images/patty_cooked.png", 0.2)
        self.patty_burnt_image = self.resize_image("images/patty_burnt.png", 0.2)


        self.canvas.create_rectangle(
            870, 455, 1035, 630,
            fill="#BFC5C9",
            outline="#555555",
            width=3
        )

        self.canvas.create_rectangle(
            878, 463, 1027, 622,
            fill="#CDD2D5",
            outline="#9AA0A4",
            width=1
        )

        köfte_positions = [
            (884, 470), (954, 470),
            (884, 518), (954, 518),
            (884, 566), (954, 566)
        ]

        for x, y in köfte_positions:

            self.canvas.create_oval(
                x, y + 15, x + 63, y + 40,
                fill="#D4605F",
                outline="#9C3B3B",
                width=2
            )

            self.canvas.create_oval(
                x, y, x + 63, y + 35,
                fill="#D4605F",
                outline="#9C3B3B",
                width=2
            )

            self.canvas.create_arc(
                x + 5, y + 3, x + 58, y + 31,
                start=20,
                extent=140,
                style="arc",
                outline="#F5A3A0",
                width=2
            )

            acik_benekler = [
                (x + 14, y + 10),
                (x + 30, y + 6),
                (x + 46, y + 11),
                (x + 22, y + 21),
                (x + 40, y + 22)
            ]

            for sx, sy in acik_benekler:
                self.canvas.create_oval(
                    sx, sy, sx + 4, sy + 3,
                    fill="#F2A9A5",
                    outline="#E08A86"
                )

            koyu_benekler = [
                (x + 22, y + 11),
                (x + 38, y + 14),
                (x + 12, y + 20),
                (x + 31, y + 25)
            ]

            for sx, sy in koyu_benekler:
                self.canvas.create_oval(
                    sx, sy, sx + 3, sy + 2,
                    fill="#B04545",
                    outline=""
                )

        köfte_top_positions = [
            (921, 480),
            (921, 528),
            (921, 576)
        ]
        for x, y in köfte_top_positions:

            self.canvas.create_oval(
                x, y + 15, x + 63, y + 40,
                fill="#D4605F",
                outline="#9C3B3B",
                width=2
            )

            self.canvas.create_oval(
                x, y, x + 63, y + 35,
                fill="#D4605F",
                outline="#9C3B3B",
                width=2
            )

            self.canvas.create_arc(
                x + 5, y + 3, x + 58, y + 31,
                start=20,
                extent=140,
                style="arc",
                outline="#FAC0BC",
                width=2
            )

            acik_benekler = [
                (x + 14, y + 10),
                (x + 30, y + 6),
                (x + 46, y + 11),
                (x + 22, y + 21),
                (x + 40, y + 22)
            ]

            for sx, sy in acik_benekler:
                self.canvas.create_oval(
                    sx, sy, sx + 4, sy + 3,
                    fill="#F7BDB9",
                    outline="#E8958F"
                )

            koyu_benekler = [
                (x + 22, y + 11),
                (x + 38, y + 14),
                (x + 12, y + 20),
                (x + 31, y + 25)
            ]

            for sx, sy in koyu_benekler:
                self.canvas.create_oval(
                    sx, sy, sx + 3, sy + 2,
                    fill="#B85050",
                    outline=""
                )
        self.canvas.create_rectangle(
            884, 470, 1027, 616,
            fill="",
            outline="",
            tags="raw_patty_source"
        )
                        
        self.grill_patties = {}
        self.dragged_patty = None
        self.patty_drag_origin = None
        self.patty_from_grill = False


        self.canvas.tag_bind(
            "raw_patty_source",
            "<Button-1>",
            self.start_drag_patty
        )
        self.canvas.tag_bind(
            "raw_patty_source",
            "<B1-Motion>",
            self.drag_patty
        )
        self.canvas.tag_bind(
            "raw_patty_source",
            "<ButtonRelease-1>",
            self.stop_drag_patty
        )
        self.canvas.tag_bind(
            "grill_patty",
            "<Button-1>",
            self.start_drag_grill_patty
        )

        self.canvas.tag_bind(
            "grill_patty",
            "<B1-Motion>",
            self.drag_patty
        )

        self.canvas.tag_bind(
            "grill_patty",
            "<ButtonRelease-1>",
            self.finish_grill_patty_drag
        )
        
    def start_drag_patty(self, event):
        self.dragged_patty = self.canvas.create_image(
            event.x,
            event.y,
            image=self.patty_raw_image,
            tags=("moving_patty", "grill_patty")
        )
        self.patty_drag_offset = (0, 0)

    def drag_patty(self, event):
        if self.dragged_patty is not None:
            self.canvas.coords(
                self.dragged_patty,
                event.x,
                event.y
            )

    def stop_drag_patty(self, event):
        if self.dragged_patty is None:
            return

        item = self.dragged_patty
        x, y = self.canvas.coords(item)

        self.grill_patties[item] = {
            "state": "raw",
            "x": x,
            "y": y
        }

        self.canvas.tag_bind(
            item,
            "<Button-1>",
            self.start_drag_grill_patty
        )
        self.canvas.tag_bind(
            item,
            "<B1-Motion>",
            self.drag_patty
        )
        self.canvas.tag_bind(
            item,
            "<ButtonRelease-1>",
            self.finish_grill_patty_drag
        )

        if 350 <= x <= 700 and 300 <= y <= 432:
            self.window.after(
                10000,
                lambda item=item: self.cook_patty(item)
            )

        self.dragged_patty = None


    def cook_patty(self, item):
        if item in self.grill_patties:
            self.canvas.itemconfig(item, image=self.patty_cooked_image)
            self.grill_patties[item]["state"] = "cooked"
            self.window.after(10000, lambda: self.burn_patty(item))

    def burn_patty(self, item):
        if item in self.grill_patties:
            self.canvas.itemconfig(item, image=self.patty_burnt_image)
            self.grill_patties[item]["state"] = "burnt"

    def start_drag_grill_patty(self, event):
        item = self.canvas.find_withtag("current")[0]

        self.dragged_patty = item
        self.patty_from_grill = True
        self.patty_drag_origin = self.canvas.coords(item)

    def finish_grill_patty_drag(self, event):
        item = self.dragged_patty

        if item is None:
            return

        x, y = self.canvas.coords(item)
        state = self.grill_patties[item]["state"]

        if 10 <= x <= 95 and 600 <= y <= 730 and state == "burnt":
            self.canvas.delete(item)
            del self.grill_patties[item]

        elif 450 <= x <= 650 and 480 <= y <= 700 and state == "cooked":
            self.add_burger_item(self.patty_cooked_image)
            self.canvas.delete(item)
            del self.grill_patties[item]

        self.dragged_patty = None
        self.patty_from_grill = False