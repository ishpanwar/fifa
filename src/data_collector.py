import json
from io import BytesIO
from pathlib import Path
import requests
import pandas as pd
from bs4 import BeautifulSoup
from config import FIFA_STANDINGS_URL, DATA_DIR

REQUIRED = ["group", "team", "played", "won", "drawn", "lost", "goals_for", "goals_against", "points"]

def normalize(frame: pd.DataFrame) -> pd.DataFrame:
    frame = frame.copy()
    frame.columns = [str(c).strip().lower().replace(" ", "_") for c in frame.columns]
    aliases = {"group_name": "group", "country": "team", "gf": "goals_for", "ga": "goals_against",
               "gd": "goal_difference", "mp": "played", "w": "won", "d": "drawn", "l": "lost", "pts": "points"}
    frame = frame.rename(columns={k: v for k, v in aliases.items() if k in frame.columns})
    if "group" not in frame or "team" not in frame:
        raise ValueError("Input must contain at least 'group' and 'team' columns.")
    numeric = ["played", "won", "drawn", "lost", "goals_for", "goals_against", "points"]
    for col in numeric:
        if col not in frame:
            frame[col] = 0
        frame[col] = pd.to_numeric(frame[col], errors="coerce").fillna(0).astype(int)
    if "goal_difference" not in frame:
        frame["goal_difference"] = frame["goals_for"] - frame["goals_against"]
    else:
        frame["goal_difference"] = pd.to_numeric(frame["goal_difference"], errors="coerce").fillna(
            frame["goals_for"] - frame["goals_against"]).astype(int)
    return frame

def load_snapshot(file_obj) -> pd.DataFrame:
    name = getattr(file_obj, "name", "").lower()
    raw = file_obj.getvalue() if hasattr(file_obj, "getvalue") else file_obj.read()
    if name.endswith(".json"):
        payload = json.loads(raw.decode("utf-8"))
        frame = pd.DataFrame(payload if isinstance(payload, list) else payload.get("standings", []))
    else:
        frame = pd.read_csv(BytesIO(raw))
    frame = normalize(frame)
    out = DATA_DIR / "latest_standings.csv"
    frame.to_csv(out, index=False)
    return frame

def fetch_fifa_page() -> pd.DataFrame:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; FIFAAnalysisBot/1.0)"}
    response = requests.get(FIFA_STANDINGS_URL, headers=headers, timeout=25)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")
    # FIFA may render standings client-side; do not pretend a static page parse is complete.
    tables = pd.read_html(str(soup))
    if not tables:
        raise ValueError("No HTML standings table found; use a downloaded CSV/JSON snapshot.")
    frame = normalize(tables[0])
    frame.to_csv(DATA_DIR / "latest_standings.csv", index=False)
    return frame
