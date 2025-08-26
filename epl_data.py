import requests
import pandas as pd
import os
from dotenv import load_dotenv

load_dotenv()

API_TOKEN = os.getenv("API_TOKEN")
BASE_URL = "https://api.football-data.org/v4/competitions/PL/standings"

def fetch_standings():
    headers = {"X-Auth-Token": API_TOKEN}
    response = requests.get(BASE_URL, headers=headers)

    if response.status_code != 200:
        raise Exception(f"API Error: {response.status_code} - {response.text}")

    data = response.json()

    standings = []
    for team in data["standings"][0]["table"]:
        standings.append({
            "Pos": team["position"],
            "Team": team["team"]["name"],
            "P": team["playedGames"],
            "W": team["won"],
            "D": team["draw"],
            "L": team["lost"],
            "GF": team["goalsFor"],
            "GA": team["goalsAgainst"],
            "GD": team["goalDifference"],
            "Pts": team["points"]
        })

    return pd.DataFrame(standings)
