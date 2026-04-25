"""Shared helpers for Pravaha demo PDF generation."""
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether
)
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT, TA_JUSTIFY


def make_styles():
    ss = getSampleStyleSheet()
    custom = {
        "Title": ParagraphStyle(
            "DocTitle", parent=ss["Title"],
            fontName="Helvetica-Bold", fontSize=16, alignment=TA_CENTER,
            spaceAfter=4, textColor=colors.HexColor("#0f4c5c"),
        ),
        "SubTitle": ParagraphStyle(
            "SubTitle", parent=ss["Normal"],
            fontName="Helvetica", fontSize=10, alignment=TA_CENTER,
            spaceAfter=10, textColor=colors.HexColor("#444"),
        ),
        "H2": ParagraphStyle(
            "H2", parent=ss["Heading2"],
            fontName="Helvetica-Bold", fontSize=11.5, spaceBefore=10,
            spaceAfter=4, textColor=colors.HexColor("#0f4c5c"),
        ),
        "H3": ParagraphStyle(
            "H3", parent=ss["Heading3"],
            fontName="Helvetica-Bold", fontSize=10, spaceBefore=6,
            spaceAfter=2, textColor=colors.HexColor("#222"),
        ),
        "Body": ParagraphStyle(
            "Body", parent=ss["Normal"],
            fontName="Helvetica", fontSize=9.5, leading=12.5,
            alignment=TA_JUSTIFY, spaceAfter=4,
        ),
        "Small": ParagraphStyle(
            "Small", parent=ss["Normal"],
            fontName="Helvetica", fontSize=8, leading=10,
            textColor=colors.HexColor("#555"),
        ),
        "Mono": ParagraphStyle(
            "Mono", parent=ss["Normal"],
            fontName="Courier", fontSize=9, leading=11,
        ),
        "Right": ParagraphStyle(
            "Right", parent=ss["Normal"],
            fontName="Helvetica", fontSize=9.5, alignment=TA_RIGHT,
        ),
    }
    return custom


def build_pdf(filename, story, title=""):
    doc = SimpleDocTemplate(
        filename, pagesize=A4,
        leftMargin=18*mm, rightMargin=18*mm,
        topMargin=15*mm, bottomMargin=15*mm,
        title=title,
    )
    doc.build(story)


def kv_table(rows, col_widths=None, label_color="#f0f4f5"):
    """Two-column key/value table with light label shading."""
    if col_widths is None:
        col_widths = [55*mm, 110*mm]
    t = Table(rows, colWidths=col_widths)
    t.setStyle(TableStyle([
        ("FONT", (0, 0), (-1, -1), "Helvetica", 9),
        ("FONT", (0, 0), (0, -1), "Helvetica-Bold", 9),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor(label_color)),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("BOX", (0, 0), (-1, -1), 0.4, colors.grey),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.lightgrey),
    ]))
    return t


def data_table(header, rows, col_widths, align_right_cols=()):
    full = [header] + rows
    t = Table(full, colWidths=col_widths, repeatRows=1)
    style = [
        ("FONT", (0, 0), (-1, 0), "Helvetica-Bold", 9),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0f4c5c")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONT", (0, 1), (-1, -1), "Helvetica", 9),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("BOX", (0, 0), (-1, -1), 0.4, colors.grey),
        ("INNERGRID", (0, 0), (-1, -1), 0.3, colors.lightgrey),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f7faf9")]),
    ]
    for c in align_right_cols:
        style.append(("ALIGN", (c, 1), (c, -1), "RIGHT"))
    t.setStyle(TableStyle(style))
    return t


def hospital_letterhead(hospital_name, address, phone, email):
    styles = make_styles()
    return [
        Paragraph(hospital_name.upper(), styles["Title"]),
        Paragraph(f"{address}<br/>Tel: {phone} | Email: {email}", styles["SubTitle"]),
    ]


def insurer_letterhead(insurer_name, tagline, irda_no):
    styles = make_styles()
    return [
        Paragraph(insurer_name.upper(), styles["Title"]),
        Paragraph(f"{tagline}<br/>IRDAI Registration No: {irda_no}", styles["SubTitle"]),
    ]


def fmt_inr(n):
    return f"Rs. {n:,.2f}"


def small_spacer(h=4):
    return Spacer(1, h)
