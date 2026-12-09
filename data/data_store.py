import os
from datetime import datetime
import pandas as pd

DATA_DIR = "records"
SCORES_FILE = "scores.csv"
EVENTS_FILE = "events.csv"

SCORES_COLUMNS = ["game_id", "player", "played_at", "score", "duration_sec",
                  "orders_completed", "orders_failed", "items_ok",
                  "items_wrong", "burnt_patties"]

EVENTS_COLUMNS = ["game_id", "t", "event_type", "detail", "score_after", "lives_after"]

def set_data_dir(path):
    global DATA_DIR
    DATA_DIR = path

def init_storage():
    if not os.path.exists(DATA_DIR):
        os.makedirs(DATA_DIR)

    if not os.path.exists(os.path.join(DATA_DIR,SCORES_FILE)):
        df = pd.DataFrame(columns=SCORES_COLUMNS)
        df.to_csv(os.path.join(DATA_DIR, SCORES_FILE), index=False, encoding="utf-8")

    if not os.path.exists(os.path.join(DATA_DIR,EVENTS_FILE)):
        df = pd.DataFrame(columns=EVENTS_COLUMNS)
        df.to_csv(os.path.join(DATA_DIR, EVENTS_FILE), index=False, encoding="utf-8")

def sanitize_name(name):
    if name is None:
        name = "Player"
    else:
        name = name.translate(str.maketrans('', '', ',"\'')) #I used strip but it just removed these chars from the begin and the end
        namelist = name.split() # Deleting whitesapce and keeping names inside teh list
        name= " ".join(namelist)[:20]
        name= name.strip() #No whitspace at the end

        if not name:
            name= "Player"
    return name

def next_game_id():
    try:
        df = pd.read_csv(os.path.join(DATA_DIR,SCORES_FILE), encoding="utf-8")
        if not len(df["game_id"]):
            return 1
        else:
            next_id = df["game_id"].max() +1
            return int(next_id)
    except Exception:
        return int(datetime.now().strftime("%y%m%d%H%M%S"))

def save_session(summary):
    try:
        init_storage()
        game_id= next_game_id()
        player = sanitize_name(summary["player"])
        played_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Adding to file: scores.csv
        df = pd.DataFrame(columns=SCORES_COLUMNS)
        df.loc[len(df)] = [game_id, player, played_at, summary["score"],
                           summary["duration_sec"],summary["orders_completed"],
                           summary["orders_failed"], summary["items_ok"],
                           summary["items_wrong"], summary["burnt_patties"]]

        df.to_csv(os.path.join(DATA_DIR, SCORES_FILE),
                  mode="a",
                  index=False,
                  header=False,
                  encoding="utf-8")

    # Adding to file: event.csv
        if len(summary["events"]):
            df = pd.DataFrame(summary["events"])
            df["game_id"] = game_id
            df = df[EVENTS_COLUMNS]

            df.to_csv(os.path.join(DATA_DIR, EVENTS_FILE) ,
                      mode= "a",
                      index=False,
                      header = False,
                      encoding="utf-8")

        return game_id
    except Exception as ex:
        print(ex)
        return None

def load_scores():
    try:
        df = pd.read_csv(os.path.join(DATA_DIR,SCORES_FILE))
        df_list = ["game_id","score","orders_completed","orders_failed", "items_ok", "items_wrong", "burnt_patties"]
        for item in df_list:
            df[item] = pd.to_numeric(df[item], errors="coerce").fillna(0).astype(int)

        df["player"] = df["player"].fillna("Player").astype(str)

        df["played_at"] = pd.to_datetime(df["played_at"], errors="coerce")
        df["duration_sec"] = pd.to_numeric(df["duration_sec"], errors="coerce").fillna(0).astype(float)


        df = (
            df[df["game_id"] != 0] #delete the records id = 0
            .drop_duplicates(subset=["game_id"], keep="first") #delete duplicates
            .sort_values(by="game_id", ignore_index=True) #sort
        )

        return df
    except Exception:
        return pd.DataFrame(columns=SCORES_COLUMNS)

def load_events():
    try:
        df = pd.read_csv(os.path.join(DATA_DIR, EVENTS_FILE), dtype={"detail": str})

        df_list = ["game_id","score_after", "lives_after"]
        for item in df_list:
            df[item] = pd.to_numeric(df[item], errors="coerce").fillna(0).astype(int)

        df["t"] = pd.to_numeric(df["t"], errors="coerce").fillna(0).astype(float)

        df["detail"] = df["detail"].fillna("").astype(str)
        df["event_type"] = df["event_type"].fillna("").astype(str)

        df.sort_values(
            by=["game_id", "t"],
            ascending=[True, True],
            na_position="last",
            ignore_index=True,
            inplace=True
        )

        return df
    except Exception:
            return pd.DataFrame(columns=EVENTS_COLUMNS)



