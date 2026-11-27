from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Flowable,
    Image,
    KeepTogether,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "documents" / "T_Hariharan_Executive_Profile.pdf"
PLUM = colors.HexColor("#49334F")
MUTED_PLUM = colors.HexColor("#80658A")
LAVENDER = colors.HexColor("#E9DFF0")
PALE_LILAC = colors.HexColor("#D8C5E5")
LIGHT_SURFACE = colors.HexColor("#F3EDF6")
CHARCOAL = colors.HexColor("#352B38")
GREY = colors.HexColor("#655A68")
LINE = colors.HexColor("#D8C9E0")


class Rule(Flowable):
    def __init__(self, width):
        super().__init__()
        self.width = width
        self.height = 1

    def draw(self):
        self.canv.setStrokeColor(LAVENDER)
        self.canv.setLineWidth(0.7)
        self.canv.line(0, 0, self.width, 0)


def paint_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(LIGHT_SURFACE)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(PALE_LILAC)
    canvas.rect(0, A4[1] - 7 * mm, A4[0], 7 * mm, fill=1, stroke=0)
    canvas.restoreState()


def build_pdf():
    doc = SimpleDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        rightMargin=17 * mm,
        leftMargin=17 * mm,
        topMargin=13 * mm,
        bottomMargin=12 * mm,
        title="T. Hariharan | Executive Profile",
        author="Fu-Glide Innovation Intelligence Network",
        subject="One-page professional profile",
    )
    width = A4[0] - doc.leftMargin - doc.rightMargin
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(
        name="Name", parent=styles["Title"], fontName="Helvetica-Bold",
        fontSize=24, leading=27, textColor=PLUM, alignment=TA_LEFT, spaceAfter=4,
    ))
    styles.add(ParagraphStyle(
        name="Role", parent=styles["Normal"], fontName="Helvetica-Bold",
        fontSize=10.4, leading=14, textColor=MUTED_PLUM, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        name="Org", parent=styles["Normal"], fontName="Helvetica",
        fontSize=9.1, leading=12, textColor=GREY, spaceAfter=4,
    ))
    styles.add(ParagraphStyle(
        name="Meta", parent=styles["Normal"], fontName="Helvetica",
        fontSize=8.2, leading=11, textColor=GREY,
    ))
    styles.add(ParagraphStyle(
        name="SectionHead", parent=styles["Heading2"], fontName="Helvetica-Bold",
        fontSize=9.4, leading=11, textColor=PLUM, spaceBefore=1, spaceAfter=4,
    ))
    styles.add(ParagraphStyle(
        name="BodySmall", parent=styles["BodyText"], fontName="Helvetica",
        fontSize=8.25, leading=11.2, textColor=CHARCOAL, spaceAfter=3,
    ))
    styles.add(ParagraphStyle(
        name="BodyTight", parent=styles["BodyText"], fontName="Helvetica",
        fontSize=7.8, leading=10.2, textColor=CHARCOAL, spaceAfter=2,
    ))
    styles.add(ParagraphStyle(
        name="Contact", parent=styles["Normal"], fontName="Helvetica",
        fontSize=8, leading=11, textColor=CHARCOAL,
    ))

    story = []
    portrait = Image(str(ROOT / "assets" / "images" / "hariharan-photo.png"), width=39 * mm, height=42 * mm, kind="proportional")
    portrait.hAlign = "RIGHT"
    heading = [
        Paragraph("T. HARIHARAN", styles["Name"]),
        Paragraph("Founder &amp; CEO", styles["Role"]),
        Paragraph("Fu-Glide Innovation Intelligence Network", styles["Org"]),
        Paragraph("<b>Founded:</b> 17 October 2024<br/><b>Location:</b> Tamil Nadu, India", styles["Meta"]),
    ]
    header = Table([[heading, portrait]], colWidths=[width - 43 * mm, 43 * mm])
    header.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (1, 0), (1, 0), "RIGHT"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), 0),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    story.extend([header, Rule(width), Spacer(1, 7)])

    def section(title, content):
        return [Paragraph(title.upper(), styles["SectionHead"]), content]

    story.extend(section(
        "Professional Summary",
        Paragraph(
            "T. Hariharan is a young entrepreneur, business leader and founder of Fu-Glide Innovation Intelligence Network, an innovation-driven organisation established in Tamil Nadu, India. Driven by interests in entrepreneurship, business management, emerging technologies and innovation, he aims to connect education, technology, business and opportunities.",
            styles["BodySmall"],
        ),
    ))

    education = [
        [Paragraph("<b>School</b><br/>Cheran Vidyalaya Matric Higher Secondary School", styles["BodyTight"]),
         Paragraph("<b>Undergraduate</b><br/>NPR Arts and Science College, Dindigul<br/>B.Com in Computer Applications", styles["BodyTight"]),
         Paragraph("<b>Postgraduate</b><br/>Gananam School of Business<br/>MBA, Operations &amp; Marketing", styles["BodyTight"])],
    ]
    edu_table = Table(education, colWidths=[width / 3] * 3)
    edu_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), LAVENDER),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("INNERGRID", (0, 0), (-1, -1), 0.5, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 7),
        ("RIGHTPADDING", (0, 0), (-1, -1), 7),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.extend(section("Education", edu_table))
    story.append(Spacer(1, 7))

    leadership = Paragraph(
        "Hariharan founded Fu-Glide on 17 October 2024 and, as Founder and CEO, leads its strategic vision, business development, innovation initiatives, partnerships and growth activities. The organisation's focus includes Artificial Intelligence, technology education, software and website development, robotics and automation, business consulting, corporate training, entrepreneurship development, research and development, and innovation initiatives.",
        styles["BodySmall"],
    )
    story.extend(section("Entrepreneurial Leadership", leadership))

    expertise_text = (
        "Artificial Intelligence  |  Business Innovation  |  Technology  |  Entrepreneurship  |  "
        "Robotics &amp; Automation  |  Business Development  |  Education  |  Research &amp; Development"
    )
    expertise = Paragraph(expertise_text, styles["BodySmall"])
    story.extend(section("Areas of Expertise", expertise))

    vision = Paragraph(
        "His ambition is to build a globally recognised, multidisciplinary innovation ecosystem originating from Tamil Nadu - connecting education, technology and business, empowering young people and rural talent, and turning innovative ideas into practical opportunities.",
        styles["BodySmall"],
    )
    story.extend(section("Vision", vision))

    contact = Paragraph(
        '<link href="https://www.fuglide.com" color="#49334F">www.fuglide.com</link>'
        '&nbsp;&nbsp; | &nbsp;&nbsp;'
        '<link href="mailto:fuglide@gmail.com" color="#49334F">fuglide@gmail.com</link>'
        '&nbsp;&nbsp; | &nbsp;&nbsp;+91 91507 92336&nbsp;&nbsp; | &nbsp;&nbsp;+91 75500 65583',
        styles["Contact"],
    )
    story.extend(section("Professional Contact", contact))
    story.append(Spacer(1, 5))
    footer = Table(
        [[Paragraph("Building connections, empowering innovation and creating meaningful opportunities.", styles["Meta"])]],
        colWidths=[width],
    )
    footer.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), PALE_LILAC),
        ("LINEABOVE", (0, 0), (-1, 0), 0.7, MUTED_PLUM),
        ("LEFTPADDING", (0, 0), (-1, -1), 8),
        ("RIGHTPADDING", (0, 0), (-1, -1), 8),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    story.append(KeepTogether(footer))
    doc.build(story, onFirstPage=paint_page, onLaterPages=paint_page)


if __name__ == "__main__":
    build_pdf()
