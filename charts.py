import matplotlib 
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def generate_trend_chart(data):
    names = [row[0] for row in data]
    trends = [row[1] for row in data]

    plt.figure(figsize=(10, 6))
    plt.bar(names, trends)
    plt.xlabel("Игра")
    plt.ylabel("Рост популярности (позиции)")
    plt.title("ТОП-5 игр по росту популярности в Steam")
    plt.tight_layout()
    plt.savefig("static/trends.png")
    plt.close()