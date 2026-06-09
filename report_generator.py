from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime
import os

def generate_report(target, open_ports):

    if not os.path.exists("reports"):
        os.makedirs("reports")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"reports/CyberShield_Report_{timestamp}.pdf"

    pdf = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph("CyberShield Security Report", styles['Title'])
    content.append(title)

    content.append(Spacer(1, 20))

    target_text = Paragraph(
        f"Target IP: {target}",
        styles['Normal']
    )

    content.append(target_text)

    content.append(Spacer(1, 20))

    for item in open_ports:

        line = Paragraph(
            f"Port: {item['port']} | "
            f"Service: {item['service']} | "
            f"Risk: {item['risk']}",
            styles['Normal']
        )

        content.append(line)

        content.append(Spacer(1, 10))

    pdf.build(content)

    return filename