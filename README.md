# Hamburger Game
 
A restaurant kitchen game built with **Python and Tkinter**. Customers order burgers, fries and drinks. You grill the patties, assemble the plate by drag and drop, and serve the orders before the customers lose patience.
 
Every finished game is saved, so you can open a **statistics screen** with charts (score history, trend, leaderboard, accuracy, common mistakes) built with **pandas, numpy and matplotlib**.
 
---
 
## Table of Contents
 
1. [Features](#features)
2. [Requirements](#requirements)
3. [Installation and Running](#installation-and-running)
4. [How to Play](#how-to-play)
5. [Project Structure](#project-structure)
6. [Data Format](#data-format)
7. [Public API (Data Layer)](#public-api-data-layer)
8. [Testing with Sample Data](#testing-with-sample-data)
9. [Team and Responsibilities](#team-and-responsibilities)
10. [Project Status](#project-status)
11. [Design Decisions and Known Limitations](#design-decisions-and-known-limitations)
---
 
## Features
 
- Drag and drop kitchen: ingredients, stove, drink and fries machines, plate and trash can
- Three customer orders at the same time, each with its own patience bar
- Patties go through three stages on the stove: raw, ready, burnt
- Fries and drinks refill automatically after you take one
- Three lives and a score counter
- Player name entry and a saved result after every game
- Statistics screen with five charts and a leaderboard table
## Requirements
 
- Python 3.9 or newer
- Tkinter (included with the standard Python installer; on some Linux distributions install `python3-tk`)
- Third-party packages:
| Package | Used for |
|---|---|
| pandas | reading, cleaning and saving the score data |
| numpy | statistics (mean, median, standard deviation, trend, percentile) |
| matplotlib | charts embedded in the Tkinter statistics screen |
 
## Installation and Running
 
```bash
# 1. Get the project and open its folder
cd hamburger-game
 
# 2. (Optional) create a virtual environment
python -m venv venv
# Windows: venv\Scripts\activate
# macOS / Linux: source venv/bin/activate
 
# 3. Install the dependencies
pip install pandas numpy matplotlib
 
# 4. Start the game
python ui.py
```
 
The `data/` folder and the two CSV files are created automatically on the first run.
 
## How to Play
 
1. Enter your name on the start screen and press **Start**.
2. Look at the three orders on the left. Each order lists the items the customer wants.
3. Drag ingredients from the source boxes to the **plate**, or straight onto an order.
4. Put raw meat on a **stove** spot. Take the patty off when it is **ready** (brown). Raw and burnt patties cannot be served.
5. Drag fries and drinks from their machines. After you take one, the slot refills over time.
6. Drag the finished **plate** onto an order to serve it.
7. Drag a plate or a burnt patty to the **trash** to throw it away.
### Rules (default values)
 
| Rule | Value |
|---|---|
| Starting lives | 3 |
| Correct item | +10 points |
| Completed order | +20 bonus points |
| Wrong item or expired order | -1 life |
| Patty is raw | under 5 seconds on the stove |
| Patty is ready | 5 to 10 seconds |
| Patty is burnt | over 10 seconds |
| Order patience | 45 seconds |
 
The game ends when you have no lives left. The exact constants live at the top of `logic.py`.
 
### Drop rules
 
| You drag | You drop on | Result |
|---|---|---|
| Ingredient, fries, drink, ready patty | Plate | Added to the plate |
| Same items | An order | Delivered to that order |
| Raw meat | A stove spot | Starts cooking |
| Plate | An order | The whole plate is delivered |
| Plate | Trash | Plate is emptied |
| Raw or burnt patty | An order | Counts as a wrong item (lose a life) |
| Raw or burnt patty | Plate | Rejected, no penalty |
| Anything | Empty space or trash | Nothing happens, the item disappears |
 
## Project Structure
 
```
hamburger-game/
├── ui.py              # Main file: window, screens, drawing, drag and drop, game loop
├── logic.py           # Game rules, timers, event log, session summary
├── data_store.py      # Saving and loading scores and events (CSV, pandas)
├── analytics.py       # Statistics and leaderboard (pandas, numpy)
├── charts.py          # Matplotlib figures for the statistics screen
├── sample_data.py     # Generates fake games for testing
├── README.md
└── data/
    ├── scores.csv     # One row per finished game
    └── events.csv     # One row per in-game event
```
 
### Dependency direction
 
```
            ui.py
           /     \
      logic.py   data_store.py / analytics.py / charts.py
                         |
                    CSV files in data/
```
 
- `ui.py` calls both sides.
- `logic.py` knows nothing about the screen or the files (no Tkinter, no pandas).
- The data modules know nothing about the game rules or the screen.
## Data Format
 
All files use **UTF-8**. Column names and order are defined once, in `data_store.py`.
 
### `data/scores.csv` (one row per game)
 
| Column | Type | Meaning |
|---|---|---|
| game_id | integer | Increasing number, unique per game |
| player | text | Cleaned player name (max 20 characters, no commas or quotes) |
| played_at | text | `YYYY-MM-DD HH:MM:SS` |
| score | integer | Final score |
| duration_sec | float | Game time in seconds |
| orders_completed | integer | Orders finished |
| orders_failed | integer | Orders that timed out |
| items_ok | integer | Correct deliveries |
| items_wrong | integer | Rejected deliveries |
| burnt_patties | integer | Burnt patties taken from the stove |
 
### `data/events.csv` (one row per event)
 
| Column | Type | Meaning |
|---|---|---|
| game_id | integer | Links the event to `scores.csv` |
| t | float | Game seconds since the start |
| event_type | text | One of the event types below |
| detail | text | Extra information (see below) |
| score_after | integer | Score after the event |
| lives_after | integer | Lives after the event |
 
### Event types
 
| event_type | When | detail |
|---|---|---|
| game_start | A new game starts | Player name |
| item_ok | An item was accepted by an order | Item name |
| item_wrong | An item was rejected | Item name |
| order_complete | An order was completed | Order number (0, 1, 2) |
| order_timeout | An order ran out of time | Order number |
| burnt_patty | A burnt patty was taken from the stove | Stove number (0 to 3) |
| game_over | Lives reached zero | empty |
 
### Item names
 
`bottom_bun`, `top_bun`, `lettuce`, `cheese`, `raw_meat`, `raw_patty`, `patty`, `burnt_patty`, `fries`, `drink`, `plate`
 
## Public API (Data Layer)
 
Functions the other modules are allowed to call.
 
### `data_store.py`
 
| Function | Returns | Description |
|---|---|---|
| `init_storage()` | nothing | Creates the `data` folder and CSV files with headers. Never overwrites existing data |
| `set_data_dir(path)` | nothing | Changes the data folder (use it for tests so real scores are not touched) |
| `sanitize_name(name)` | text | Trims, collapses spaces, removes commas and quotes, limits to 20 characters, empty becomes `Player` |
| `save_session(summary)` | game_id or `None` | Appends one row to `scores.csv` and the events to `events.csv`. Returns `None` instead of crashing when saving fails |
| `load_scores()` | DataFrame | Cleaned scores, sorted by `game_id`. Empty table with correct columns if the file is missing or broken |
| `load_events()` | DataFrame | Cleaned events, sorted by `game_id` and `t`. Never raises |
 
`summary` is a dictionary with the keys `player`, `score`, `duration_sec`, `orders_completed`, `orders_failed`, `items_ok`, `items_wrong`, `burnt_patties` and `events` (a list of event dictionaries with `t`, `event_type`, `detail`, `score_after`, `lives_after`).
 
### `analytics.py`
 
| Function | Returns | Description |
|---|---|---|
| `get_overview(player=None)` | dict | `games_played`, `best_score`, `average_score`, `median_score`, `std_score`, `last_score`, `accuracy_percent`, `average_duration`, `trend_text`, `percentile_last`. Safe on empty data |
| `get_leaderboard(n=10)` | list of tuples | `(rank, player, best_score, date_text)`, one row per player, ties go to the earlier game |
| `get_last_game_id()` | int or `None` | Highest `game_id` |
| `get_trend(scores)` | dict | `trend_text` (`improving`, `declining`, `flat`, `not_enough_data`), `slope`, `intersect` |
| `get_percentile(all_scores)` | float | Percent of games that scored lower than the last one |
| `moving_average(values, window)` | list | Same length as the input |
| `get_mistake_counts(player=None)` | dict | `wrong_items` (item to count), `burnt_patty`, `order_timeout` |
| `get_score_timeline(game_id=None)` | dict | `t`, `score`, `complete_times`, `timeout_times` |
 
Player names are compared **case-insensitively** (`ali` and `Ali` are the same player).
 
### `charts.py`
 
| Function | Returns | Description |
|---|---|---|
| `build_all_figures(game_id=None, player=None)` | dict of `Figure` | Keys: `score_timeline`, `history`, `leaderboard`, `accuracy`, `mistakes`. A failing chart is replaced by an error figure, the others still work |
| `make_empty_figure(message)` | Figure | Placeholder with a centered message (for example "No data yet...") |
| `export_figure_png(fig, path)` | bool | Saves a figure as PNG (used for reports) |
 
Charts return `matplotlib.figure.Figure` objects. They never call `pyplot.show()`, so they can be embedded in Tkinter safely.
 
## Testing with Sample Data
 
Never test against your real scores. Use a separate folder:
 
1. Call `data_store.set_data_dir("test_data")`.
2. Run `sample_data.py` to create fake games (several players, scores, events).
3. Call the `analytics.py` and `charts.py` functions and check the results.
4. Delete the `test_data` folder when you are finished.
Useful checks:
 
- Delete the CSV files, then call every public function. Nothing may crash, and empty values or placeholder figures must be returned.
- Save a game with a player name that contains a comma. The CSV row must still have exactly 10 values.
- Open `scores.csv` in Excel and call `save_session`. It must return `None` and the game must keep running.
- Use `ali` and `Ali` as names. The leaderboard must show them as one player.
## Team and Responsibilities
 
| Role | Files | Main tasks |
|---|---|---|
| Backend | `logic.py` | Game rules, timers, event log, session summary |
| Frontend | `ui.py` | Drawing, drag and drop, screens, game loop, statistics window |
| Data | `data_store.py`, `analytics.py`, `charts.py`, `sample_data.py` | CSV storage, statistics, charts, sample data |
 
Rules of collaboration:
 
- Each file has one owner. Do not edit someone else's file without telling them.
- Function names, column names and event types are shared contracts. Change them only after all three members agree.
- There is exactly one `after` timer in the whole game, and it is in `ui.py`. Charts are never built inside the game loop.
## Project Status
 
| Module | Status |
|---|---|
| `data_store.py` | Done |
| `analytics.py` | Done |
| `charts.py` | In progress (empty figure and score timeline are done) |
| `sample_data.py` | Done |
| `logic.py` | Update this row |
| `ui.py` | Update this row |
| Integration (game + save + statistics screen) | Not started |
 
## Design Decisions and Known Limitations
 
- **A game is saved only when it ends.** Closing the window in the middle of a game saves nothing.
- **Duplicate saves are prevented** in `ui.py` with a flag, so one game is written once.
- **Wrong deliveries when serving a whole plate** cost at most one life, even if several items are wrong.
- **Game time, not real time,** is used for the event timestamps. Pausing the game does not distort the data.
- **Saving can fail** (for example when the CSV is open in Excel). The game shows a warning and continues.
- **The leaderboard shows each player's best game,** not every game.
- If player names contain special characters, Excel may show them incorrectly. Use *Data → From Text/CSV* and choose UTF-8.

 