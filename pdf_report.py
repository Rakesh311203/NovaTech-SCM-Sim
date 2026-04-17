from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.units import cm
import io

def generate_pdf(scenario, insights, ceo_brief, erp, tms, mrp):
    buffer = io.BytesIO()
    doc    = SimpleDocTemplate(buffer, pagesize=A4,
                               leftMargin=2*cm, rightMargin=2*cm,
                               topMargin=2*cm, bottomMargin=2*cm)
    styles = getSampleStyleSheet()
    blue   = HexColor("#185FA5")
    story  = []

    # Title
    title_style = ParagraphStyle("title", fontSize=20, textColor=blue, spaceAfter=12)
    body_style  = ParagraphStyle("body",  fontSize=10, spaceAfter=8,  leading=14)
    head_style  = ParagraphStyle("head",  fontSize=13, textColor=blue, spaceAfter=6)

    story.append(Paragraph("NovaTech Electronics — SCM Simulation Report", title_style))
    story.append(Paragraph(f"Scenario: {scenario['label']} — {scenario['description']}", body_style))
    story.append(Spacer(1, 0.4*cm))

    # KPI table
    data = [["Metric","Value"],
            ["Revenue",      f"${erp.get('revenue_usd',0)/1e6:.2f}M"],
            ["Gross margin", f"{erp.get('margin_pct',0):.0f}%"],
            ["Shipping cost",f"${tms.get('cost_usd',0)/1000:.0f}K"],
            ["Components short", str(mrp.get("shortfall_count",0))]]
    t = Table(data, colWidths=[9*cm, 8*cm])
    t.setStyle(TableStyle([
        ("BACKGROUND",(0,0),(-1,0), blue),
        ("TEXTCOLOR",(0,0),(-1,0),"white"),
        ("FONTSIZE",(0,0),(-1,-1), 9),
        ("ROWBACKGROUNDS",(0,1),(-1,-1),[HexColor("#F1EFE8"),HexColor("#FFFFFF")]),
        ("GRID",(0,0),(-1,-1), 0.5, HexColor("#CCCCCC")),
    ]))
    story.append(t)
    story.append(Spacer(1, 0.5*cm))

    # Per-module insights
    story.append(Paragraph("Module Insights", head_style))
    for module_name, insight_text in insights:
        story.append(Paragraph(f"<b>{module_name}</b>", body_style))
        story.append(Paragraph(insight_text, body_style))
        story.append(Spacer(1, 0.2*cm))

    # CEO brief
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("CEO Briefing — Cross-Module AI Synthesis", head_style))
    story.append(Paragraph(ceo_brief, body_style))

    doc.build(story)
    return buffer.getvalue()
