import requests

STEAM_CHARTS_URL = "https://api.steampowered.com/ISteamChartsService/GetMostPlayedGames/v1/"
STEAM_STORE_URL = "https://store.steampowered.com/api/appdetails"

def get_top_games(limit=30):
    response = requests.get(STEAM_CHARTS_URL)
    data = response.json()
    return data["response"]["ranks"][:limit]

def get_game_details(appid):
    response = requests.get(STEAM_STORE_URL, params={"appids": appid})
    data = response.json()

    if not data[str(appid)]["success"]:
        return None

    info = data[str(appid)]["data"]
    genres = info.get("genres", [])
    genre_names = ", ".join(g["description"] for g in genres)

    return {
        "name": info.get("name"),
        "genre": genre_names
    }