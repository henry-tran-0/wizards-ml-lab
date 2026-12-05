import time
from sqlalchemy import create_engine
from nba_api.stats.endpoints import LeagueGameLog
from nba_api.stats.static import teams

engine = create_engine("postgresql+psycopg://localhost/nba")
WAS = teams.find_team_by_abbreviation("WAS")["id"]        # Wizards team id

for season in ["2023-24", "2024-25", "2025-26"]:
    for kind, table in [("T", "team_game_logs"), ("P", "player_game_logs")]:
        df = LeagueGameLog(season=season, player_or_team_abbreviation=kind).get_data_frames()[0]
        df.columns = [c.lower() for c in df.columns]       # avoids quoted "PTS" in SQL later
        df["season"] = season
        df.to_sql(table, engine, if_exists="append", index=False)   # run once, or rows duplicate
        time.sleep(2)                                      # be polite to the API

