# Hamburger Game

A restaurant kitchen game built with **Python and Tkinter**. Customers order burgers, fries and drinks. You grill patties, build the burger by clicking and dragging, and serve every order before its patience bar runs out.

Every finished game is saved. A statistics window shows five charts and a leaderboard, built with **pandas, numpy and matplotlib**.

## Table of Contents

1. [Features](#features)
2. [Demo Video](#demo-video)
3. [Quick Start](#quick-start)
4. [How to Play](#how-to-play)
5. [Game Rules](#game-rules)
6. [Project Structure](#project-structure)
7. [Music and Sounds](#music-and-sounds)
8. [How the Parts Work Together](#how-the-parts-work-together)
9. [Saved Data and Statistics](#saved-data-and-statistics)
10. [Sample (Test) Data](#sample-test-data)
11. [Technologies Used](#technologies-used)
12. [Troubleshooting](#troubleshooting)
13. [Team](#team)
14. [Credits](#credits)

## Features

- Four customer orders at the same time, each with item icons, a patience bar and a seconds counter
- Orders with more items give more time
- Six grill slots: patties go raw, ready, burnt
- Fries, four drink types and eight optional burger ingredients
- Burger rules: bottom bun first, top bun last, every ingredient only once
- Three lives and an optional time limit (the game ends when the lives or the time run out)
- Background music (`sounds/` folder)
- Start screen with name entry, game over screen with statistics, **NEW PLAYER** button
- Statistics window: this game, history with trend, leaderboard, accuracy, mistakes

## Demo Video

[Watch the demo video](demo/demo.mp4) (about 2 minutes)

The video shows a full play-through:

1. The start screen and name entry
2. A running game: orders with their item icons and patience bars, the grill, drinks, fries and the burger assembly
3. Lives running out and the game over screen with score and leaderboard
4. The **STATS** window with the charts (for example the accuracy chart)
5. The **RESTART**, **NEW PLAYER** and **EXIT** buttons

## Quick Start

You need **Python 3.9 or newer from python.org** (it includes Tkinter). Do not use the MSYS2 Python on Windows, `pip` cannot find ready-made packages for it.

```bash
# 1. Open a terminal in the project folder (the folder that contains main.py)

# 2. (Optional) create a virtual environment
py -3.12 -m venv .venv            # Windows
.venv\Scripts\activate
# python3 -m venv .venv           # macOS / Linux
# source .venv/bin/activate

# 3. Install the libraries
pip install -r requirements.txt

# 4. Start the game
python main.py
```

Always start with `python main.py` from the project folder. It switches to the project folder, so the `images/` and `records/` folders are found from anywhere. Before the game opens, `main.py` checks that all 21 picture files exist and lists the missing ones.

## How to Play

1. Enter your name and press **CONTINUE**.
2. Read the four orders at the top. Each icon is an item the customer wants.
3. **Burger:** click the buns, patty and other ingredients to stack them in the assembly area. The first click on the buns is the bottom bun, the next one is the top bun.
4. **Patty:** drag a raw patty onto a grill slot. Wait until it turns brown (ready), then drag it onto the burger. Drag a burnt patty to the trash.
5. **Serve the burger:** drag the whole stack onto the order box. Drag it to the trash to throw it away.
6. **Fries:** click the potatoes, wait for the fries, then drag a box onto the order.
7. **Drink:** press a drink button, then drag the cup onto the order. The drink must be the one on the order.
8. When the game ends, see your score and the leaderboard. **STATS** opens the charts, **RESTART** replays with the same name, **NEW PLAYER** returns to the start screen.

## Game Rules

| Rule | Value |
|---|---|
| Lives | 3 |
| Round length | Set by `GAME_DURATION` in `backend/logic.py`: `300` = a 5-minute round, `0` = no time limit (the game then ends only when the lives run out). With a limit the screen shows "Time left", without it "Time" |
| Order time | 20 s + 10 s for every item (`ORDER_BASE_TIME`, `ORDER_TIME_PER_ITEM`). The four orders start with 0, 15, 30 and 45 extra seconds |
| Correct item | +10 points |
| Completed order | +20 points |
| Wrong item, wrong or incomplete burger, expired order | -1 life |
| Patty raw / ready / burnt | under 5 s / 5 to 10 s / over 10 s on the grill |

**Orders** always contain a bottom bun, a patty and a top bun. They may also contain up to three extras (cheese, lettuce, tomato, pickle, onion, ketchup, mayo, mustard), fries and one drink (cola, fanta, soda or water).

**The burger must match the order exactly.** A burger with a missing or extra ingredient is rejected, costs one life and counts as a wrong delivery. Fries and drinks are served separately; a wrong drink costs a life.

## Project Structure

```
project/
├── main.py                  # start here: python main.py
├── requirements.txt
├── images/                  # 21 picture files (see below)
├── sounds/                  # music (see Music and Sounds)
│   └── Fastest_Grill_in_the_Shop.mp3
├── demo/                    # demo video
│   └── demo.mp4
├── records/                 # saved games (created automatically)
├── backend/
│   └── logic.py             # rules, timers, scoring, event log
├── frontend/
│   ├── app.py               # window and screen switching
│   ├── start.py             # start and name screens
│   ├── game_screen.py       # game canvas, order drawing, the single game loop
│   ├── ingredients.py       # burger assembly
│   ├── patty.py             # grill slots and patty dragging
│   ├── kitchen.py           # drinks, fries, equipment drawing
│   ├── game_over.py         # result screen, leaderboard, buttons
│   └── stats_window.py      # statistics window with 5 charts
└── data/
    ├── data_store.py        # saving and loading the CSV files
    ├── analytics.py         # statistics (pandas, numpy)
    ├── charts.py            # matplotlib figures
    └── sample_data.py       # fake games for testing the charts
```

### Pictures (`images/`)

`restaurant.png`, `username_photo.jpeg`, `game_over_bg.png`, `bun_bottom.png`, `bun_top.png`, `lettuce.png`, `tomato.png`, `cheese.png`, `pickle.png`, `onion.png`, `sauce_ketchup_layer.png`, `sauce_mayo_layer.png`, `sauce_mustard_layer.png`, `patty_raw.png`, `patty_cooked.png`, `patty_burnt.png`, `fry_box.png`, `cup_kola.png`, `cup_fanta.png`, `cup_gazoz.png`, `cup_su.png`

## Music and Sounds

Music and sound effects live in the `sounds/` folder, next to `main.py` and `images/`:

```
project/
├── images/     # pictures
└── sounds/     # music and sound effects
```

| File | What it is |
|---|---|
| `sounds/Fastest_Grill_in_the_Shop.mp3` | Background music (about 3 minutes, 4 MB) |

To change the music, put another file in `sounds/` and use its file name in the code. Keep the file name exactly as written, including upper and lower case, or the game cannot find it.

## How the Parts Work Together

```
main.py -> StartScreen -> GameScreen -> GameOverScreen
                              |               |
                          logic.py      data_store, analytics, stats window (charts)
```

- **`logic.py` knows nothing about the screen or the files.** It holds the score, lives, orders, grill and the event log.
- **`GameScreen`** reads `logic` and calls its functions. One `after` loop updates `logic` every 0.1 s and refreshes the screen.
- When the game ends, `GameOverScreen` saves the result **once** with `data_store.save_session`, then reads statistics from `analytics`.
- The statistics window asks `charts.build_all_figures` for five figures and embeds them in Tkinter.

## Saved Data and Statistics

Saved games go to the `records/` folder (UTF-8 CSV files).

**`records/scores.csv`** (one row per game): `game_id`, `player`, `played_at`, `score`, `duration_sec`, `orders_completed`, `orders_failed`, `items_ok`, `items_wrong`, `burnt_patties`

**`records/events.csv`** (one row per event): `game_id`, `t`, `event_type`, `detail`, `score_after`, `lives_after`

Event types: `game_start`, `item_ok`, `item_wrong`, `order_complete`, `order_timeout`, `burnt_patty`, `game_over`.

Statistics (`analytics.py`): average, median, standard deviation, accuracy, trend (a line fitted with `numpy.polyfit`), percentile of the last game, leaderboard (best game of every player), mistake counts. Player names are compared without case (`ali` and `Ali` are the same player).

Saving never crashes the game. If a file cannot be written (for example it is open in Excel), the game over screen shows a warning.

## Sample (Test) Data

The game does **not** use the sample data. `data/sample_data.py` only exists so the charts can be developed and checked without playing 30 games. It writes to a separate `test_data/` folder, never to `records/`.

```bash
python data/sample_data.py        # run from the project folder
```

To preview the statistics window with fake data (for example for a demo):

1. Back up the real files: copy `records/scores.csv` and `records/events.csv` somewhere safe.
2. Copy the two CSV files from `test_data/` into `records/`.
3. Start the game. The leaderboard and charts are now filled with the fake games.
4. Restore your backup when you want real records again.

To export the charts as PNG files for a report, run `python data/charts.py` from the project folder. The images are written to `report_images/`.

## Technologies Used

| Library / Topic | Used for | Where |
|---|---|---|
| **tkinter** (standard library) | Windows, canvas drawing, buttons, drag and drop, the single `after` game loop, `ttk.Notebook` for the statistics window | `frontend/*.py` |
| **Pillow (PIL)** | Loading and resizing pictures, order icons | `frontend/*.py` |
| **pandas** | Saving and loading CSV files, cleaning data, filtering by player, leaderboard | `data/data_store.py`, `data/analytics.py` |
| **numpy** | Mean, median, standard deviation, percentile, trend line (`polyfit`), interpolation for chart markers | `data/analytics.py`, `data/charts.py` |
| **matplotlib** | Five charts (line, bar, horizontal bar, donut) embedded with `FigureCanvasTkAgg` | `data/charts.py`, `frontend/stats_window.py` |
| **random, datetime, os, sys** | Random orders, timestamps, file paths and folders | `logic.py`, `data_store.py`, `main.py` |

Techniques: three-layer design (rules, interface, data), event-driven programming, CSV file handling, data cleaning, descriptive statistics, trend analysis, error handling that never stops the game.

## Troubleshooting

| Problem | Solution |
|---|---|
| `main.py` lists missing pictures | Put the `images/` folder next to `main.py` and check the file names above (including upper/lower case and `.jpeg`) |
| `FileNotFoundError: ../images/...` | An old file still uses `../images/`. Replace it with `images/` in all files |
| `pip install` tries to build `cmake` or fails with SSL errors | You are using the MSYS2 Python. Install Python from python.org and create a new virtual environment |
| `No module named 'tkinter'` | Reinstall Python and keep "tcl/tk and IDLE" selected (Linux: `sudo apt install python3-tk`) |
| There is no music | Check that `sounds/Fastest_Grill_in_the_Shop.mp3` exists next to `main.py` (exact file name) and that the computer volume is on |
| The result is not saved | Close `records/scores.csv` if it is open in Excel |
| Characters look wrong in Excel | Use Data, From Text/CSV and choose UTF-8 |
| Fries or drinks do not match | Each drink on an order is a specific drink: cola, fanta, soda or water |

Tip: keep the project in a short folder path without commas or OneDrive sync (for example `C:\projects\hamburger`).

## Team

| Role | Files |
|---|---|
| Backend | `backend/logic.py` |
| Frontend | `frontend/*.py`, `main.py` |
| Data | `data/*.py` |

## Credits

- Music: "Fastest Grill in the Shop"