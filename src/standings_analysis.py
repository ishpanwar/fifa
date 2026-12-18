import pandas as pd
from src.data_collector import normalize

def analyse_standings(frame: pd.DataFrame) -> pd.DataFrame:
    df = normalize(frame)
    df["goal_difference"] = df["goals_for"] - df["goals_against"] if "goals_for" in df else df["goal_difference"]
    df = df.sort_values(["group", "points", "goal_difference", "goals_for", "team"],
                        ascending=[True, False, False, False, True]).reset_index(drop=True)
    df["group_position"] = df.groupby("group").cumcount() + 1
    # This is a descriptive proxy only, not a calibrated qualification probability.
    group_sizes = df.groupby("group")["team"].transform("count").clip(lower=1)
    df["qualification_indicator"] = (1 - (df["group_position"] - 1) / group_sizes).round(3)
    return df
