from PIL import Image, ImageTk
import logic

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

        self.grill_items = {}      
        self.grill_states = {}     
        self.dragged_patty = None  


        self.canvas.tag_bind("raw_patty_source", "<Button-1>", self.start_drag_source_patty)
        self.canvas.tag_bind("raw_patty_source", "<B1-Motion>", self.drag_patty)
        self.canvas.tag_bind("raw_patty_source", "<ButtonRelease-1>", self.drop_source_patty)

        self.canvas.tag_bind("grill_patty", "<Button-1>", self.start_drag_grill_patty)
        self.canvas.tag_bind("grill_patty", "<B1-Motion>", self.drag_patty)
        self.canvas.tag_bind("grill_patty", "<ButtonRelease-1>", self.drop_grill_patty)

    def find_grill_slot(self, x, y):
        for index, (cx, cy) in enumerate(self.grill_slots):
            if cx - 58 <= x <= cx + 58 and cy - 33 <= y <= cy + 33:
                return index
        return None

    def drag_patty(self, event):
        if self.dragged_patty is not None:
            item = self.dragged_patty["item"]
            self.canvas.coords(item, event.x, event.y)
            self.canvas.tag_raise(item)

    def start_drag_source_patty(self, event):
        item = self.canvas.create_image(
            event.x, event.y,
            image=self.patty_raw_image
        )
        self.dragged_patty = {"item": item, "stove": None}

    def drop_source_patty(self, event):
        if self.dragged_patty is None:
            return
        item = self.dragged_patty["item"]
        self.dragged_patty = None

        slot = self.find_grill_slot(event.x, event.y)
        if slot is not None and logic.put_on_stove(slot):
            self.canvas.coords(item, *self.grill_slots[slot])
            self.canvas.addtag_withtag("grill_patty", item)
            self.grill_items[slot] = item
            self.grill_states[slot] = "raw_patty"
        else:
            self.canvas.delete(item)

    def start_drag_grill_patty(self, event):
        found = self.canvas.find_withtag("current")
        if not found:
            return
        for slot, item in self.grill_items.items():
            if item == found[0]:
                self.dragged_patty = {"item": item, "stove": slot}

    def drop_grill_patty(self, event):
        if self.dragged_patty is None or self.dragged_patty["stove"] is None:
            return
        item = self.dragged_patty["item"]
        slot = self.dragged_patty["stove"]
        self.dragged_patty = None

        state = logic.get_patty_state(logic.stoves[slot]["cook_time"])

        if self.in_zone(event.x, event.y, self.TRASH_ZONE):
            logic.take_from_stove(slot)
            self.remove_grill_patty(slot)
        elif (state == "patty"
              and self.in_zone(event.x, event.y, self.BURGER_ZONE)
              and self.add_burger_item("patty", self.patty_cooked_image)):
            logic.take_from_stove(slot)
            self.remove_grill_patty(slot)
        else:
            
            self.canvas.coords(item, *self.grill_slots[slot])

    def remove_grill_patty(self, slot):
        self.canvas.delete(self.grill_items.pop(slot))
        self.grill_states.pop(slot, None)

    def update_grill(self):
        images = {
            "raw_patty": self.patty_raw_image,
            "patty": self.patty_cooked_image,
            "burnt_patty": self.patty_burnt_image,
        }
        for slot, item in self.grill_items.items():
            state = logic.get_patty_state(logic.stoves[slot]["cook_time"])
            if self.grill_states.get(slot) != state:
                self.canvas.itemconfig(item, image=images[state])
                self.grill_states[slot] = state
