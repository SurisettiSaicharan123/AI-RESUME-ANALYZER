from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet
import os

def generate_report(score, skills, missing_skills, suggestions):

    if not os.path.exists("reports"):
        os.makedirs("reports")

    filename = "reports/ATS_Report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Resume Analyzer Report</b>", styles["Heading1"]))

    story.append(Paragraph(f"<b>ATS Score:</b> {score}%", styles["BodyText"]))

    story.append(Paragraph("<b>Detected Skills</b>", styles["Heading2"]))

    story.append(Paragraph(", ".join(skills), styles["BodyText"]))

    story.append(Paragraph("<b>Missing Skills</b>", styles["Heading2"]))

    if missing_skills:
        story.append(Paragraph(", ".join(missing_skills), styles["BodyText"]))
    else:
        story.append(Paragraph("No Missing Skills", styles["BodyText"]))

    story.append(Paragraph("<b>AI Suggestions</b>", styles["Heading2"]))

    story.append(Paragraph(str(suggestions), styles["BodyText"]))

    doc.build(story)

    return filename