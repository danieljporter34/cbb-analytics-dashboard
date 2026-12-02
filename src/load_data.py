from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


def fetch_torvik_team_data(season: int = 2027) -> pd.DataFrame:
  """Fetches BartTorvik efficiency and Four Factors data, merging into a single parquet."""
  # 1. Base results & efficiency (no header row)
  base_url = f"https://barttorvik.com/{season}_team_results.csv"
  base_cols = [
      "rank",
      "team",
      "conf",
      "record",
      "adj_o",
      "adj_o_rk",
      "adj_d",
      "adj_d_rk",
      "barthag",
      "barthag_rk",
      "eff_margin",
      "record_conf",
      "wins",
      "losses",
      "games",
      "adj_tempo",
      "adj_tempo_rk",
  ]

  print(f"Fetching {season} BartTorvik team results...")
  base_df = pd.read_csv(
      base_url, header=None, usecols=range(len(base_cols)), names=base_cols
  )

# 2. Four Factors (use header=None so row 0 isn't dropped during the active season)
  ff_url = f"https://barttorvik.com/{season}_fffinal.csv"
  print(f"Fetching {season} BartTorvik four factors...")

  ff_indices = [0, 1, 3, 5, 7, 9, 11, 13, 15]
  ff_names = [
      "team",
      "off_efg",
      "def_efg",
      "off_ftr",
      "def_ftr",
      "off_orb",
      "def_orb",
      "off_to",
      "def_to",
  ]
  ff_df = pd.read_csv(
      ff_url, header=None, usecols=ff_indices, names=ff_names
  )
  ff_df = ff_df[ff_df["team"] != "TeamName"]  # Safely drop header if present

  # Clean strings before merging
  base_df["team"] = base_df["team"].astype(str).str.strip()
  base_df["conf"] = base_df["conf"].astype(str).str.strip()
  ff_df["team"] = ff_df["team"].astype(str).str.strip()

  merged_df = pd.merge(base_df, ff_df, on="team", how="inner")

  # Convert all numeric metrics to floats/ints
  numeric_cols = [
      "rank",
      "adj_o",
      "adj_o_rk",
      "adj_d",
      "adj_d_rk",
      "barthag",
      "barthag_rk",
      "eff_margin",
      "wins",
      "losses",
      "games",
      "adj_tempo",
      "adj_tempo_rk",
      "off_efg",
      "def_efg",
      "off_to",
      "def_to",
      "off_orb",
      "def_orb",
      "off_ftr",
      "def_ftr",
  ]
  for col in numeric_cols:
    merged_df[col] = pd.to_numeric(merged_df[col], errors="coerce")

  processed_path = DATA_DIR / f"torvik_teams_{season}.parquet"
  merged_df.to_parquet(processed_path, index=False)
  print(f"Successfully processed {len(merged_df)} teams to {processed_path}")

  return merged_df

from pathlib import Path
import pandas as pd

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)


def fetch_torvik_team_data(season: int = 2027) -> pd.DataFrame:
  """Fetches BartTorvik efficiency and Four Factors data, merging into a single parquet."""
  base_url = f"https://barttorvik.com/{season}_team_results.csv"
  base_cols = [
      "rank",
      "team",
      "conf",
      "record",
      "adj_o",
      "adj_o_rk",
      "adj_d",
      "adj_d_rk",
      "barthag",
      "barthag_rk",
      "eff_margin",
      "record_conf",
      "wins",
      "losses",
      "games",
      "adj_tempo",
      "adj_tempo_rk",
  ]

  print(f"Fetching {season} BartTorvik team results...")
  base_df = pd.read_csv(
      base_url, header=None, usecols=range(len(base_cols)), names=base_cols
  )

  ff_url = f"https://barttorvik.com/{season}_fffinal.csv"
  print(f"Fetching {season} BartTorvik four factors...")

  ff_indices = [0, 1, 3, 5, 7, 9, 11, 13, 15]
  ff_names = [
      "team",
      "off_efg",
      "def_efg",
      "off_ftr",
      "def_ftr",
      "off_orb",
      "def_orb",
      "off_to",
      "def_to",
  ]
  ff_df = pd.read_csv(
      ff_url, header=None, usecols=ff_indices, names=ff_names
  )
  ff_df = ff_df[ff_df["team"] != "TeamName"]

  base_df["team"] = base_df["team"].astype(str).str.strip()
  base_df["conf"] = base_df["conf"].astype(str).str.strip()
  ff_df["team"] = ff_df["team"].astype(str).str.strip()

  merged_df = pd.merge(base_df, ff_df, on="team", how="inner")

  numeric_cols = [
      "rank",
      "adj_o",
      "adj_o_rk",
      "adj_d",
      "adj_d_rk",
      "barthag",
      "barthag_rk",
      "eff_margin",
      "wins",
      "losses",
      "games",
      "adj_tempo",
      "adj_tempo_rk",
      "off_efg",
      "def_efg",
      "off_to",
      "def_to",
      "off_orb",
      "def_orb",
      "off_ftr",
      "def_ftr",
  ]
  for col in numeric_cols:
    merged_df[col] = pd.to_numeric(merged_df[col], errors="coerce")

  processed_path = DATA_DIR / f"torvik_teams_{season}.parquet"
  merged_df.to_parquet(processed_path, index=False)
  print(f"Successfully processed {len(merged_df)} teams to {processed_path}")

  return merged_df


def fetch_torvik_games(season: int) -> pd.DataFrame:
  """Fetches BartTorvik game-by-game schedule, pre-game ratings, and results."""
  url = f"https://barttorvik.com/{season}_super_sked.csv"
  print(f"Fetching {season} BartTorvik game schedule & results...")

  # Exact column indices verified from super_sked.csv
  col_map = {
      0: "game_id",
      1: "date",
      2: "matchup_type",
      6: "neutral_site",
      8: "team1",
      9: "team1_adj_o",
      10: "team1_adj_d",
      11: "team1_barthag",
      13: "team1_tempo",
      14: "team2",
      15: "team2_adj_o",
      16: "team2_adj_d",
      17: "team2_barthag",
      19: "team2_tempo",
      23: "is_completed",
      27: "team1_score",
      28: "team2_score",
      29: "winner",
      30: "loser",
      46: "team1_rank",
      47: "team2_rank",
      52: "torvik_team1_win_prob",
      53: "torvik_team2_win_prob",
  }

  indices = sorted(col_map.keys())
  names = [col_map[i] for i in indices]

  games_df = pd.read_csv(
      url, header=None, usecols=indices, names=names, low_memory=False
  )

  # Clean text columns
  for col in ["game_id", "matchup_type", "team1", "team2", "winner", "loser"]:
    games_df[col] = games_df[col].astype(str).str.strip()

  # Parse date into proper datetime for chronological splits and sorting
  games_df["date"] = pd.to_datetime(games_df["date"], format="%m/%d/%y", errors="coerce")

  # Convert numeric columns cleanly
  numeric_cols = [
      "neutral_site",
      "team1_adj_o",
      "team1_adj_d",
      "team1_barthag",
      "team1_tempo",
      "team2_adj_o",
      "team2_adj_d",
      "team2_barthag",
      "team2_tempo",
      "is_completed",
      "team1_score",
      "team2_score",
      "team1_rank",
      "team2_rank",
      "torvik_team1_win_prob",
      "torvik_team2_win_prob",
  ]
  for col in numeric_cols:
    games_df[col] = pd.to_numeric(games_df[col], errors="coerce")

  # Standardize is_completed as clean boolean (True = played, False = upcoming)
  games_df["is_completed"] = games_df["is_completed"].fillna(0).astype(int) == 1

  # Add helpful target columns for completed games
  games_df["team1_margin"] = games_df["team1_score"] - games_df["team2_score"]
  games_df["team1_win"] = (games_df["team1_margin"] > 0).astype("Int64")
  games_df.loc[~games_df["is_completed"], "team1_win"] = pd.NA

  out_path = DATA_DIR / f"games_{season}.parquet"
  games_df.to_parquet(out_path, index=False)

  completed_count = games_df["is_completed"].sum()
  upcoming_count = (~games_df["is_completed"]).sum()
  print(
      f"Saved {len(games_df)} games to {out_path} "
      f"({completed_count} completed, {upcoming_count} upcoming)"
  )
  return games_df


if __name__ == "__main__":
  fetch_torvik_team_data(season=2027)
  fetch_torvik_games(season=2026)  # Training set (2025-26 completed season)
  fetch_torvik_games(season=2027)  # Test set + live upcoming slate (2026-27)