import matplotlib
import numpy as np
import analytics as an
matplotlib.use("TkAgg")
from matplotlib.figure import Figure
import data_store as ds
import os

# figür boyutu (yaklaşık 7 x 4 inç),
# dpi (100),
# renk (mavi, yeşil, kırmızı, turuncu, gri)

FIGSIZE = (7,4)
DPI = 100
TREND_TITLES = {
        "improving": "improving",
        "declining": "declining",
        "flat": "flat",
        "not_enough_data": "not enough data",
    }

def make_empty_figure(message ="No data yet..."):
    fig = Figure(figsize= FIGSIZE)
    ax = fig.add_subplot(111)

    # Ortaya mesajı yaz (transform=ax.transAxes koordinatları 0.0 ile 1.0 arasına sabitler)
    ax.text(
        0.5, 0.5,
        message,
        ha="center",
        va="center",
        fontsize=12,
        color="#666666",
        transform=ax.transAxes
    )

    # Eksenleri, çizgileri ve etiketleri tamamen gizle
    ax.set_axis_off()

    return fig


def add_markers(ax, t, score, times, color, label):
    if len(times) == 0:          # olay yoksa çizme, lejant da boş çıkmasın
        return
    y = np.interp(times, t, score)
    ax.scatter(times, y, color=color, s=60, zorder=2, label=label)


def make_score_timeline_figure(game_id=None):
    data = an.get_score_timeline(game_id)
    if not data["t"]:
        return make_empty_figure()          # parantez var

    fig = Figure(figsize=FIGSIZE)
    ax = fig.add_subplot(111)

    ax.plot(data["t"], data["score"], label="Score", zorder=1)
    add_markers(ax, data["t"], data["score"], data["complete_times"], "green", "Order completed")
    add_markers(ax, data["t"], data["score"], data["timeout_times"], "red", "Order timeout")

    ax.set_title("Score Timeline")
    ax.set_xlabel("Duration (seconds)")
    ax.set_ylabel("Score")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.legend()
    fig.tight_layout()
    return fig


def make_history_figure(player=None):
    df = ds.load_scores()
    df = an.filter_by_player(df, player).tail(20)

    if not len(df):
        return make_empty_figure()
    score_list= df["score"].tolist()
    average_list = an.moving_average(score_list, 3)


    get_trend_dict = an.get_trend(score_list)
    trend_text = get_trend_dict["trend_text"]
    slope = get_trend_dict["slope"]
    intersect = get_trend_dict["intersect"]

    x = np.arange(1,len(score_list)+1)

    fig = Figure(figsize=FIGSIZE)
    ax = fig.add_subplot(111)
    ax.bar(x, score_list,label="Score", color = "purple")
    ax.plot(x, average_list, label="Moving Average", zorder=3, color = "orange")

    if not trend_text == "not_enough_data":
        y =slope* np.arange(len(score_list)) +intersect
        ax.plot(
            x,
            y,
            color='red',
            linestyle='--',
            linewidth=2,
            label= trend_text
        )


    title = "Score History"
    if player:
        title = player + ": " + title
    title += " (" + TREND_TITLES[trend_text] + ")"
    ax.set_title(title)

    ax.grid(True, linestyle="--", alpha=0.5)
    ax.set_xlabel("Game number")
    ax.set_ylabel("Score")
    ax.legend()
    fig.tight_layout()
    return fig


def make_leaderboard_figure():
    top_of_list = an.get_leaderboard(10)
    if not len(top_of_list): return make_empty_figure()

    player= []
    score=[]
    for item in top_of_list:
        player.append(item[1])
        score.append(item[2])

    fig = Figure(figsize=FIGSIZE)
    ax = fig.add_subplot(111)

    bars= ax.barh(
            player,
            score,
            color='pink',
            linewidth=2,
            edgecolor='black',
            # label= "Fill"
        )
    ax.bar_label(bars, padding=3)
    ax.invert_yaxis()
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.set_title("Leaderboard")
    ax.set_xlabel("Best score")
    # ax.set_ylabel("Score")
    # ax.legend()
    fig.tight_layout()
    ax.set_xlim(0, max(score) * 1.15)
    return fig


def make_accuracy_figure(player=None):
    df = ds.load_scores()
    df = an.filter_by_player(df,player)
    if not len(df): return make_empty_figure("No deliveries yet")

    total_items_ok = int(sum(df["items_ok"]))
    total_items_wrong = int(sum(df["items_wrong"]))
    if total_items_ok==0 and total_items_wrong==0:
        return make_empty_figure("No deliveries yet")

    accuracy_rate = round(total_items_ok / (total_items_ok + total_items_wrong) *100,2)

    fig = Figure(figsize=FIGSIZE)
    ax = fig.add_subplot(111)
    ax.pie([total_items_ok,total_items_wrong],
           labels=[f"Correct: {total_items_ok}",f"Wrong: {total_items_wrong}"] ,
           colors=["green","red"],
           shadow = True,
           wedgeprops={
               'edgecolor': 'white',  # Dilimler arası çizgi rengi
               'linewidth': 1,  # Çizgi kalınlığı
               'linestyle': '-',  # Çizgi stili ('-', '--', ':')
               'width': 0.4,  # 1'den küçük değer verilirse Donut (halka) grafiği olur
               'alpha': 0.9  # Saydamlık (0 ile 1 arası)
           }
           )

    ax.text(
        0.5, 0.5,  # Eksenin tam ortası (X=0.5, Y=0.5)
        f"{accuracy_rate}%",
        transform=ax.transAxes,  # 0-1 arası eksen koordinat sistemini kullanır
        ha='center',  # Yatay olarak ortalar
        va='center',  # Dikey olarak ortalar
        fontsize=20,
        fontweight='bold',
        color='#333333'
    )

    ax.set_title("Accuracy")
    ax.legend(loc='upper left')
    fig.tight_layout()
    return fig


def make_mistakes_figure(player=None):
    get_mistake_counts_dics =an.get_mistake_counts(player)
    wrong_items = get_mistake_counts_dics["wrong_items"]
    burnt_patty = get_mistake_counts_dics["burnt_patty"]
    order_timeout = get_mistake_counts_dics["order_timeout"]

    if wrong_items =={} and burnt_patty == 0 and order_timeout == 0:
        return make_empty_figure("No mistakes yet")

    labels, values, colors = [], [], []

    for item, count in sorted(wrong_items.items(), key=lambda pair: pair[1], reverse=True):
        labels.append(item)
        values.append(count)
        colors.append("purple")

    if burnt_patty > 0:
        labels.append("burnt patty")
        values.append(burnt_patty)
        colors.append("brown")
    if order_timeout > 0:
        labels.append("order timeout")
        values.append(order_timeout)
        colors.append("red")

    fig = Figure(figsize=FIGSIZE)
    ax = fig.add_subplot(111)
    bars = ax.bar(
        labels,
        values,
        color=colors,
        linewidth=2,
        edgecolor='black',
    )

    ax.bar_label(bars, padding=3)
    ax.grid(True, linestyle="--", alpha=0.4)
    ax.set_title("Mistakes" if not player else player + ": Mistakes")
    ax.set_xlabel("Items")
    ax.set_ylabel("Count")
    ax.set_ylim(0, max(values) * 1.15)
    fig.tight_layout()
    return fig


def build_all_figures(game_id=None, player=None):
    score_timeline = Figure(figsize=FIGSIZE)
    history = Figure(figsize=FIGSIZE)
    leaderboard = Figure(figsize=FIGSIZE)
    accuracy = Figure(figsize=FIGSIZE)
    mistakes = Figure(figsize=FIGSIZE)

    try:
        score_timeline = make_score_timeline_figure(game_id)
    except Exception as ex:
        print(ex)
        score_timeline = make_empty_figure("Error")

    #2
    try:
        history = make_history_figure(player)
    except Exception as ex:
        print(ex)
        history = make_empty_figure("Error")
    #3
    try:
        leaderboard = make_leaderboard_figure()
    except Exception as ex:
        print(ex)
        leaderboard = make_empty_figure("Error")
    #4
    try:
        accuracy = make_accuracy_figure(player)
    except Exception as ex:
        print(ex)
        accuracy = make_empty_figure("Error")
    #5
    try:
        mistakes = make_mistakes_figure(player)
    except Exception as ex:
        print(ex)
        mistakes = make_empty_figure("Error")

    return {
        "score_timeline" : score_timeline,
        "history" : history,
        "leaderboard" : leaderboard,
        "accuracy" : accuracy,
        "mistakes" : mistakes
    }

def export_figure_png(fig, path):
    try:
        folder = os.path.dirname(path)
        if folder:
            os.makedirs(folder, exist_ok=True)
        fig.savefig(path, dpi=DPI, bbox_inches="tight")
        return True
    except Exception as ex:
        print(ex)
        return False


# if __name__ == "__main__":
    # make_empty_figure("No data yet...").savefig("data/grafik_1.png",
    #                                             dpi=DPI,
    #                                             bbox_inches="tight")
    # make_score_timeline_figure(3).savefig("data/grafik_2.png",
    #                                             dpi=DPI,
    #                                             bbox_inches="tight")
    # make_history_figure("Ali").savefig("data/grafik_3.png",
    #                                             dpi=DPI,
    #                                             bbox_inches="tight")
    # make_leaderboard_figure().savefig("data/grafik_4.png",
    #                                             dpi=DPI,
    #                                             bbox_inches="tight")
    # make_accuracy_figure("ali").savefig("data/grafik_5.png",
    #                                             dpi=DPI,
    #                                             bbox_inches="tight")
    # make_mistakes_figure(player=None).savefig("data/grafik_6.png",
    #                                             dpi=DPI,
    #                                             bbox_inches="tight")
    # figures = build_all_figures(game_id=None, player="ali")
    # print(list(figures.keys()))
    # for name, fig in figures.items():
    #     export_figure_png(fig, "report_images/" + name + ".png")
    # print(an.get_score_timeline(None))