import streamlit as st
import pandas as pd
from config import DATA_DIR, REPORTS_DIR
from src.data_collector import load_snapshot, fetch_fifa_page
from src.standings_analysis import analyse_standings
from src.ollama_analyzer import analyse_with_ollama
from src.pdf_report import create_pdf_report

st.set_page_config(page_title="FIFA 2026 AI Agent", page_icon="⚽", layout="wide")
st.title("⚽ FIFA 2026 AI Agent")
st.caption("Tournament data analysis • Local Ollama commentary • PDF reporting")

with st.sidebar:
    st.header("Data source")
    uploaded = st.file_uploader("Upload standings CSV or JSON", type=["csv", "json"])
    if st.button("Try FIFA source"):
        with st.spinner("Checking FIFA page..."):
            try:
                frame = fetch_fifa_page()
                st.session_state["standings"] = frame
                st.success(f"Loaded {len(frame)} rows from FIFA page.")
            except Exception as exc:
                st.error(f"Could not parse the FIFA page: {exc}. Upload a CSV/JSON snapshot instead.")

if uploaded:
    try:
        frame = load_snapshot(uploaded)
        st.session_state["standings"] = frame
        st.success(f"Successfully loaded {len(frame)} team rows.")
    except Exception as exc:
        st.error(f"File could not be loaded: {exc}")

frame = st.session_state.get("standings")
if frame is None:
    st.info("Upload a standings CSV/JSON file to begin. The tournament standings page may no longer provide live data.")
    st.stop()

analysis = analyse_standings(frame)
c1, c2, c3 = st.columns(3)
c1.metric("Teams", len(analysis))
c2.metric("Groups", analysis["group"].nunique() if "group" in analysis else 0)
c3.metric("Group leaders", analysis.groupby("group").head(1).shape[0] if "group" in analysis else 0)

st.subheader("Standings")
st.dataframe(analysis, use_container_width=True, hide_index=True)

st.subheader("Group leaders")
if "group" in analysis:
    leaders = analysis.groupby("group", as_index=False).head(1)
    st.dataframe(leaders[["group", "team", "points", "goal_difference"]], use_container_width=True, hide_index=True)

if st.button("Generate AI analysis with Ollama"):
    with st.spinner("Asking local Ollama model..."):
        try:
            st.session_state["ai_text"] = analyse_with_ollama(analysis)
        except Exception as exc:
            st.error(f"Ollama analysis unavailable: {exc}")

if st.session_state.get("ai_text"):
    st.subheader("AI analysis")
    st.write(st.session_state["ai_text"])

if st.button("Generate PDF report"):
    path = create_pdf_report(analysis, st.session_state.get("ai_text", "AI analysis not generated."))
    st.success(f"Report created: {path.name}")
    st.download_button("Download PDF", path.read_bytes(), file_name=path.name, mime="application/pdf")
