from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table
from reportlab.lib.units import inch
import os

def generate_pdf_report(findings, summary, path="app/data/reports/security_report.pdf"):
    os.makedirs(os.path.dirname(path), exist_ok=True)

    doc = SimpleDocTemplate(path, pagesize=A4)
    styles = getSampleStyleSheet()

    content = []
    content.append(Paragraph("Cloud Security Audit Report", styles["Title"]))
    content.append(Spacer(1, 0.3 * inch))

    content.append(Paragraph("<b>Compliance Summary</b>", styles["Heading2"]))
    table_data = [["Framework", "Violations"]]
    for fw, count in summary.items():
        table_data.append([fw, str(count)])

    table = Table(table_data)
    content.append(table)
    content.append(Spacer(1, 0.3 * inch))

    content.append(Paragraph("<b>Findings</b>", styles["Heading2"]))

    for f in findings:
        block = f"""
        <b>ID:</b> {f["id"]}<br/>
        <b>Service:</b> {f["service"]}<br/>
        <b>Resource:</b> {f.get("resource", "")}<br/>
        <b>Issue:</b> {f["issue"]}<br/>
        <b>Severity:</b> {f["severity"]}<br/>
        <b>ML Risk:</b> {f["ml_risk_level"]} ({f["ml_risk_score"]})<br/>
        <b>Compliance:</b> {", ".join([c["framework"] for c in f.get("compliance", [])])}
        <br/><br/>
        """
        content.append(Paragraph(block, styles["BodyText"]))
        content.append(Spacer(1, 0.2 * inch))

    doc.build(content)
    return path
