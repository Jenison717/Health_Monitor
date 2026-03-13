from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def create_report(name, age, age_label, bmi, risk, percent, score, advice):

    doc = SimpleDocTemplate(f"{name}_report.pdf")

    styles = getSampleStyleSheet()

    elements = []

    elements.append(Paragraph("Hypertension Clinical Report",
                              styles['Title']))

    elements.append(Spacer(1, 20))

    elements.append(Paragraph(f"Patient Name: {name}", styles['Normal']))
    elements.append(Paragraph(f"Age: {age} years", styles['Normal']))
    elements.append(Paragraph(f"Model Age Group: {age_label}", styles['Normal']))
    elements.append(Paragraph(f"BMI: {round(bmi, 2)}", styles['Normal']))
    elements.append(Paragraph(f"Risk Level: {risk}", styles['Normal']))
    elements.append(Paragraph(f"Health Score: {score}/100",
                              styles['Normal']))
    elements.append(Paragraph(f"Risk Probability: {percent}%",
                              styles['Normal']))

    elements.append(Spacer(1, 20))

    elements.append(Paragraph("Recommendations:",
                              styles['Heading2']))

    for a in advice:
        elements.append(Paragraph(a, styles['Normal']))

    doc.build(elements)
