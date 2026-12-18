import ollama
from config import OLLAMA_HOST, OLLAMA_MODEL

def analyse_with_ollama(standings):
    client = ollama.Client(host=OLLAMA_HOST)
    compact = standings[["group", "group_position", "team", "played", "won", "drawn", "lost",
                         "goals_for", "goals_against", "goal_difference", "points"]].to_string(index=False)
    prompt = (
        "You are a cautious football data analyst. Analyse only the supplied table. "
        "Do not invent injuries, possession, player statistics, FIFA ranking, or historical facts. "
        "Clearly label missing evidence. Do not present subjective estimates as calibrated probabilities. "
        "Summarise group leaders, strengths visible in the data, caveats, and what additional data is needed.\n\n"
        + compact
    )
    result = client.generate(model=OLLAMA_MODEL, prompt=prompt)
    return result["response"]
