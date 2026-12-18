import pandas as pd
from src.standings_analysis import analyse_standings

def test_group_sort_and_position():
    df = pd.DataFrame([
        {"group":"A","team":"Team B","played":1,"won":0,"drawn":0,"lost":1,"goals_for":0,"goals_against":2,"points":0},
        {"group":"A","team":"Team A","played":1,"won":1,"drawn":0,"lost":0,"goals_for":2,"goals_against":0,"points":3},
    ])
    result = analyse_standings(df)
    assert result.iloc[0]["team"] == "Team A"
    assert result.iloc[0]["group_position"] == 1
