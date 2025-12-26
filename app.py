from flask import Flask, render_template
from clientSteam import get_top_games, get_game_details
from db import init_db, insert_stat, get_top_trends, get_trends_for_chart
from charts import generate_trend_chart

app = Flask(__name__)

@app.route("/update")
def update():
    init_db()
    games = get_top_games()

    for game in games:
        appid = game["appid"]
        rank = game["rank"]
        last_week_rank = game.get("last_week_rank", 0)

        details = get_game_details(appid)
        if details:
            insert_stat(
                appid,
                details["name"],
                details["genre"],
                rank,
                last_week_rank
            )
    return "Данные обновлены"
    
@app.route("/")
def index():
    chart_data = get_trends_for_chart()
    generate_trend_chart(chart_data)
    
    top_trends = get_top_trends()
    return render_template("index.html", games=top_trends)

if __name__ == "__main__":
    app.run(debug=True)