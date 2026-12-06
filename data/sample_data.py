import random
import data_store as ds

PLAYERS = ["Ali", "Ayşe", "Mehmet", "Zeynep"]
ds.DATA_DIR = "sample_data"

for i in range(30):
    player = random.choice(PLAYERS)
    score = random.randint(50,300)+ i*5
    duration_sec = round(random.uniform(60,180))
    orders_completed = random.randint(1,6)
    orders_failed = random.randint(0,3)
    items_ok = random.randint(3, 15)
    items_wrong = random.randint(0, 3)
    burnt_patties = random.randint(0, 2)
    events= [
        {"t": 0.0, "event_type": "game_start", "detail": player, "score_after": 0, "lives_after": 3},
        {"t": 12.3, "event_type": "item_ok", "detail": "patty", "score_after": 10, "lives_after": 3},
        {"t": 30.1, "event_type": "item_wrong", "detail": "cheese", "score_after": 10, "lives_after": 2},
        {"t": 55.0, "event_type": "order_complete", "detail": "0", "score_after": 70, "lives_after": 2},
        {"t": 85.4, "event_type": "game_over", "detail": "", "score_after": score, "lives_after": 0},
    ]
    sample_dic = {
    "player": player,
    "score": score,
    "duration_sec": duration_sec,
    "orders_completed": orders_completed,
    "orders_failed": orders_failed,
    "items_ok": items_ok,
    "items_wrong": items_wrong,
    "burnt_patties": burnt_patties,
    "events": events
}
    ds.set_data_dir(ds.DATA_DIR)
    print(ds.save_session(sample_dic))

print(ds.load_scores())


sample_summary = {
    "player": "Ali",
    "score": 70,
    "duration_sec": 85.4,
    "orders_completed": 1,
    "orders_failed": 2,
    "items_ok": 5,
    "items_wrong": 1,
    "burnt_patties": 1,
    "events": [
        {"t": 0.0,  "event_type": "game_start",     "detail": "Ali",   "score_after": 0,  "lives_after": 3},
        {"t": 12.3, "event_type": "item_ok",        "detail": "patty", "score_after": 10, "lives_after": 3},
        {"t": 30.1, "event_type": "item_wrong",     "detail": "cheese","score_after": 10, "lives_after": 2},
        {"t": 55.0, "event_type": "order_complete", "detail": "0",     "score_after": 70, "lives_after": 2},
        {"t": 85.4, "event_type": "game_over",      "detail": "",      "score_after": 70, "lives_after": 0},
    ],
}

