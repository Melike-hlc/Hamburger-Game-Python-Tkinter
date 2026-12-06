import numpy as np
import pandas as pd
import data_store as ds

TREND_THRESHOLD = 2

def filter_by_player(df, player):
    if not player:
        return df
    same_person_records = df[df["player"].str.lower() == player.lower()]
    return same_person_records


def get_trend(scores):

    if len(scores)<3:
        return {
            "trend_text":"not_enough_data",
            "slope" : 0,
            "intersect": 0
        }
    x = np.arange(len(scores))
    y = scores
    slope, intersect = np.polyfit(x ,y ,1)
    slope = float(slope)
    intersect = float(intersect)

    if slope > TREND_THRESHOLD:
        trend_text = "improving"
    elif slope < -TREND_THRESHOLD:
        trend_text = "declining"
    else:
        trend_text = "flat"

    return {
        "trend_text": trend_text,
        "slope": round(slope,2),
        "intersect": round(intersect,2)
    }


def get_overview(player=None):
    df= ds.load_scores()
    df = filter_by_player(df,player)

    if not len(df["game_id"]):
        return {"games_played" : 0,
                "best_score" : 0,
                "average_score" : 0,
                "median_score" : 0,
                "std_score" : 0,
                "last_score" : 0,
                "accuracy_percent" : 0,
                "average_duration" : 0,
                "trend_text" : "not_enough_data",
                "percentile_last" : 0}

    games_played = len(df)
    best_score= np.max(df["score"])
    average_score = np.average(df["score"])
    median_score = np.median(df["score"])
    std_score = np.std(df["score"])
    last_score = df["score"].iloc[-1]

    if sum(df["items_ok"]) + sum(df["items_wrong"]) == 0:
        accuracy_percent = 0
    else:
        accuracy_percent = sum(df["items_ok"]) / (sum(df["items_ok"]) + sum(df["items_wrong"])) *100

    average_duration= np.average(df["duration_sec"])
    trend_text = get_trend(df["score"])["trend_text"]
    percentile_last = get_percentile( df["score"])

    return {"games_played" : int(games_played),
            "best_score": int(best_score),
            "average_score": round(float(average_score),2),
            "median_score": round(float(median_score),2) ,
            "std_score": round(float(std_score),2) ,
            "last_score": int(last_score),
            "accuracy_percent": round(float(accuracy_percent),2),
            "average_duration": round(float(average_duration),2) ,
            "trend_text": trend_text,
            "percentile_last":float(percentile_last) }


def moving_average(values, window):
    if not len(values):
        return []
    if window <1 :
        window = 1

    values_series = pd.Series(values)
    result = values_series.rolling(window, min_periods=1).mean().tolist()
    return result


def get_percentile( all_scores):
    if not len(all_scores):
        return 0

    all_scores_array = np.array(all_scores)
    number_of_the_smallers = np.sum(all_scores_array < all_scores_array[-1])


    value = float(number_of_the_smallers) / float(len(all_scores_array)) *100
    return round(value,2)


def get_leaderboard(n=10):
    df= ds.load_scores()
    if not len(df):
        return []

    df = df.copy()
    df['lower_players'] = df['player'].str.lower()
    df.sort_values(
        by=["score", "played_at", "game_id"],
        ascending=[False, True, True],
        na_position="last",
        ignore_index=True,
        inplace=True
    )
    df = df.drop_duplicates(subset=['lower_players'], keep='first')
    df_n = df.head(n)


    result_list = [
        (order, player, int(score), "" if pd.isna(played_at) else str(played_at))
        for order, (player, score, played_at) in
        enumerate(zip(df_n['player'], df_n['score'], df_n['played_at']), start=1)
    ]

    return result_list


def get_last_game_id():
    df = ds.load_scores()
    if not len(df): return None
    return int(max(df["game_id"]))


def get_mistake_counts(player=None):
    df = ds.load_scores()
    df = filter_by_player(df,player)
    game_id_list = df["game_id"].tolist()

    df = ds.load_events()
    df = df[df['game_id'].isin(game_id_list)]
    if not len(df):
        return{
            "wrong_items": {},
            "burnt_patty": 0,
            "order_timeout": 0
        }

    wrong_items_df = df[df["event_type"].isin(['item_wrong'])]['detail'].value_counts()
    wrong_items = wrong_items_df.to_dict()
    for key in wrong_items:
        wrong_items[key] = int(wrong_items[key])

    burnt_patty = len(df[df["event_type"]=='burnt_patty'])
    order_timeout = len(df[df["event_type"]=='order_timeout'])


    return{
        "wrong_items": wrong_items,
        "burnt_patty": burnt_patty,
        "order_timeout": order_timeout
    }


def get_score_timeline(game_id=None):
    if game_id is None:
        game_id = get_last_game_id()
    if game_id is None:
        return {
            "t": [],
            "score": [],
            "complete_times": [],
            "timeout_times": []
        }

    df = ds.load_events()
    games = df[df["game_id"] == game_id].sort_values('t')
    if not len(games):
        return {
            "t": [],
            "score": [],
            "complete_times": [],
            "timeout_times": []
        }

    t = games["t"].tolist()
    score = games["score_after"].tolist()
    complete_times = games[games["event_type"]=='order_complete']["t"].tolist() #İki yolla yapılabilir == ya da isin() fonksiyonu
    timeout_times = games[games["event_type"]=='order_timeout']["t"].tolist()

    return {
        "t": t,
        "score": score,
        "complete_times": complete_times,
        "timeout_times": timeout_times
    }



#if __name__ == "__main__":
#get_overview
    # print(get_overview("zeYNeP"))

#moving_average
    # print(moving_average([10, 20, 30, 40], 2)) # → [10, 15, 25, 35])
    # print(moving_average([], 3)) #→ []
    # print(moving_average([50, 70, 90], 5)) #→ [50, 60, 70]
    # print(moving_average([50, 70, 90], 0)) #→ [50, 70, 90]

#get_trend
    # print(get_trend([100, 110, 120, 130]))
    # print(get_trend([130, 120, 110, 100]))
    # print(get_trend([100, 101, 100, 101]))
    # print(get_trend([100, 100, 100]))
    # print(get_trend([100, 200]))
    # print(get_trend([]))

#get_percentile
    # print(get_percentile([10, 20, 30, 40, 50]))
    # print(get_percentile([50,40,30,20,10]))
    # print(get_percentile([10, 20, 30, 40, 50, 100]))
    # print(get_percentile([70]))
    # print(get_percentile([]))

#get_leaderboard
    # print(get_leaderboard(n=10))

#get_last_game_id
    # print(get_last_game_id())

#get_mistake_counts
    #print(get_mistake_counts(player=None))
    # print(get_mistake_counts("ali"))
    # print(get_mistake_counts("Ali"))
    # print(get_mistake_counts("YokBoyleBiri"))

#get_score_timeline
    # print(get_score_timeline(game_id=None))