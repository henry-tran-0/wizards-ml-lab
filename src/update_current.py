# src/update_current.py
import time
import pandas as pd
from sqlalchemy import create_engine, text
from nba_api.stats.endpoints import LeagueGameLog

engine = create_engine("postgresql+psycopg://localhost/nba")
SEASON = "2026-27"

for kind, table in [("T", "team_game_logs"), ("P", "player_game_logs")]:
    df = LeagueGameLog(season=SEASON, player_or_team_abbreviation=kind).get_data_frames()[0]
    df.columns = [c.lower() for c in df.columns]
    df["season"] = SEASON

    have = pd.read_sql(text(f"SELECT DISTINCT game_id FROM {table} WHERE season = :s"),
                       engine, params={"s": SEASON})
    new = df[~df["game_id"].isin(have["game_id"])]

    new.to_sql(table, engine, if_exists="append", index=False)
    print(table, "added", len(new), "rows")
    time.sleep(2)