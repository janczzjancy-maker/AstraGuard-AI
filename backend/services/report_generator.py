
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)


def generate_pdf_report(incident):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        textColor=colors.HexColor("#12345A"),
        fontSize=24,
        spaceAfter=10
    )

    heading_style = ParagraphStyle(
        "CustomHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#12345A"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = styles["Normal"]

    content = []

    # Report Header
    content.append(
        Paragraph("ASTRAGUARD AI", title_style)
    )

    content.append(
        Paragraph(
            "Cyber Security Incident Report",
            styles["Heading2"]
        )
    )

    content.append(Spacer(1, 10))

    content.append(
        Paragraph(
            "Confidential Security Analysis Report",
            normal_style
        )
    )

    content.append(Spacer(1, 15))

    content.append(HRFlowable(
        width="100%",
        color=colors.HexColor("#12345A")
    ))

    # 1. Incident Summary
    content.append(
        Paragraph("1. Incident Summary", heading_style)
    )

    details = [
        ["Threat Description", escape(str(incident.get("threat", "")))],
        ["Risk Score", str(incident.get("risk_score", "")) + " / 100"],
        ["Risk Level", escape(str(incident.get("risk_level", "")))],
        ["Priority", escape(str(incident.get("priority", "")))],
        ["Date & Time", escape(str(incident.get("timestamp", "")))]
    ]

    table = Table(
        details,
        colWidths=[1.7 * inch, 4.3 * inch]
    )

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (0, -1),
         colors.HexColor("#DCE8F5")),
        ("TEXTCOLOR", (0, 0), (0, -1),
         colors.HexColor("#12345A")),
        ("GRID", (0, 0), (-1, -1), 0.7, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "TOP")
    ]))

    content.append(table)

    # 2. Detected Indicators
    content.append(
        Paragraph("2. Detected Threat Indicators", heading_style)
    )

    indicators = incident.get("detected_indicators", [])

    if indicators:
        for indicator in indicators:
            content.append(
                Paragraph(
                    "• " + escape(str(indicator)),
                    normal_style
                )
            )
    else:
        content.append(
            Paragraph("No indicators available.", normal_style)
        )

    # 3. Threat Intelligence
    content.append(
        Paragraph("3. Threat Intelligence", heading_style)
    )

    intelligence = incident.get("threat_intelligence", [])

    if intelligence:
        for item in intelligence:

            content.append(
                Paragraph(
                    "<b>Indicator:</b> " +
                    escape(str(item.get("indicator", ""))),
                    normal_style
                )
            )

            content.append(
                Paragraph(
                    "<b>Category:</b> " +
                    escape(str(item.get("category", ""))),
                    normal_style
                )
            )

            content.append(
                Paragraph(
                    "<b>Severity:</b> " +
                    escape(str(item.get("severity", ""))),
                    normal_style
                )
            )

            content.append(
                Paragraph(
                    "<b>Recommendation:</b> " +
                    escape(str(item.get("recommendation", ""))),
                    normal_style
                )
            )

            content.append(Spacer(1, 8))

    else:
        content.append(
            Paragraph(
                "Threat intelligence details unavailable.",
                normal_style
            )
        )

    # 4. Recommended Action
    content.append(
        Paragraph("4. Recommended Action", heading_style)
    )

    recommendation = incident.get(
        "recommended_action",
        "No recommendation available."
    )

    content.append(
        Paragraph(
            escape(str(recommendation)),
            normal_style
        )
    )

    # 5. Gemini AI Analysis
    content.append(
        Paragraph("5. Gemini AI Analysis", heading_style)
    )

    gemini_analysis = incident.get(
        "gemini_analysis",
        "Gemini analysis unavailable."
    )

    if gemini_analysis:

        for line in str(gemini_analysis).splitlines():

            if line.strip():
                content.append(
                    Paragraph(
                        escape(line),
                        normal_style
                    )
                )
            else:
                content.append(Spacer(1, 5))

    else:
        content.append(
            Paragraph(
                "Gemini analysis unavailable.",
                normal_style
            )
        )

    # 6. Incident Response Plan
    content.append(
        Paragraph("6. Incident Response Plan", heading_style)
    )

    response = incident.get("incident_response", {})

    actions = response.get("response_actions", [])

    if actions:
        for action in actions:
            content.append(
                Paragraph(
                    "• " + escape(str(action)),
                    normal_style
                )
            )
    else:
        content.append(
            Paragraph(
                "Response actions unavailable.",
                normal_style
            )
        )

    content.append(Spacer(1, 15))

    content.append(HRFlowable(
        width="100%",
        color=colors.grey
    ))

    content.append(Spacer(1, 10))

    content.append(
        Paragraph(
            "Generated by AstraGuard AI Cyber Threat Intelligence Platform",
            styles["Italic"]
        )
    )

    document.build(content)

    pdf = buffer.getvalue()
    buffer.close()

    return pdf
