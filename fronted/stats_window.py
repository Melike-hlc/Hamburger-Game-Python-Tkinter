import tkinter as tk
from tkinter import ttk
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import charts

TABS = [
    ("score_timeline", "This Game"),
    ("history", "History"),
    ("leaderboard", "Leaderboard"),
    ("accuracy", "Accuracy"),
    ("mistakes", "Mistakes"),
]


def open_stats_window(parent, player=None, game_id=None):
    window = tk.Toplevel(parent)
    window.title("Statistics")
    window.geometry("780x560")

    mode = tk.StringVar(value="me")
    top = ttk.Frame(window)
    top.pack(fill="x", padx=8, pady=6)

    notebook = ttk.Notebook(window)
    notebook.pack(fill="both", expand=True, padx=8, pady=(0, 8))

    frames = {}
    for key, title in TABS:
        frame = ttk.Frame(notebook)
        notebook.add(frame, text=title)
        frames[key] = frame

    def refresh():
        who = player if mode.get() == "me" else None
        figures = charts.build_all_figures(game_id, who)
        for key, frame in frames.items():
            for child in frame.winfo_children():
                child.destroy()
            canvas = FigureCanvasTkAgg(figures[key], master=frame)
            canvas.draw()
            canvas.get_tk_widget().pack(fill="both", expand=True)

    ttk.Radiobutton(top, text="Only my games", variable=mode,
                    value="me", command=refresh).pack(side="left", padx=4)
    ttk.Radiobutton(top, text="All players", variable=mode,
                    value="all", command=refresh).pack(side="left", padx=4)
    ttk.Button(top, text="Close", command=window.destroy).pack(side="right")

    refresh()
    return window
