# Wizards ML Lab

A six-week project where I learn machine learning using Washington Wizards data from the 2026-27 season.

## Week 1: Know Your Team

`notebooks/week1_wizards_eda.ipynb` is an exploratory analysis of the Wizards' first 22 games (through Dec 3, 2026). Six charts, each with a short takeaway:

- Points scored and allowed swing widely from game to game (std about 15 and 17).
- Scoring and points allowed are correlated (0.60), which points to pace.
- At home they play about 2.5 more possessions, which explains roughly half of the higher home scoring.
- Possessions explain only about a third of the variation in points; efficiency matters too.
- Margins show lopsided losses, not narrow ones (15 losses, three by 25 or more).
- AJ Dybantsa's and Kyshawn George's scoring shows no reliable trade-off over the season (correlation -0.11).

With only 22 games, these are leads, not conclusions. I'll re-run them as the season goes on.

## How it works

- `src/load_nba.py` loads completed seasons from `nba_api` into a local Postgres database.
- `src/update_current.py` adds new games from the current season.
- The notebook queries Postgres with SQL and analyzes the results with pandas.

## Run it yourself

1. Install Postgres and create a database named `nba`.
2. `pip install -r requirements.txt`
3. `python src/load_nba.py`, then `python src/update_current.py`
4. Open the notebook and Run All.

The `data/` folder is not committed. The charts are saved in the notebook so you can view them on GitHub.

## Tools

Python, pandas, SQL (Postgres), matplotlib, nba_api