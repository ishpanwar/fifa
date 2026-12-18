from datetime import date
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image
from config import REPORTS_DIR

def create_pdf_report(standings: pd.DataFrame, ai_text: str) -> Path:
    path = REPORTS_DIR / f"FIFA_Daily_Report_{date.today():%Y_%m_%d}.pdf"
    chart_path = REPORTS_DIR / "group_leaders.png"
    leaders = standings.groupby("group", as_index=False).head(1)
    plt.figure(figsize=(9, 4))
    plt.bar(leaders["team"], leaders["points"])
    plt.title("Group leaders - points")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(chart_path, dpi=150)
    plt.close()

    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(str(path), pagesize=A4)
    story = [Paragraph("FIFA World Cup 2026 - AI Analysis Report", styles["Title"]),
             Paragraph(f"Generated: {date.today():%d %B %Y}", styles["Normal"]), Spacer(1, 14),
             Paragraph("Group leaders", styles["Heading2"])]
    rows = [["Group", "Team", "Points", "GD"]] + [
        [str(r.group), str(r.team), str(r.points), str(r.goal_difference)]
        for r in leaders.itertuples()
    ]
    table = Table(rows, repeatRows=1)
    table.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,0), colors.HexColor("#17365D")),
                               ("TEXTCOLOR", (0,0), (-1,0), colors.white),
                               ("GRID", (0,0), (-1,-1), 0.4, colors.grey),
                               ("PADDING", (0,0), (-1,-1), 6)]))
    story += [table, Spacer(1, 12), Image(str(chart_path), width=450, height=200),
              Paragraph("AI analysis", styles["Heading2"]),
              Paragraph((ai_text or "Not generated").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace("\n", "<br/>"), styles["BodyText"])]
    doc.build(story)
    return path
