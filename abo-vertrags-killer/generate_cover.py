from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
W, H = 360, 576
PAPER = HexColor('#F4F1EA')
INK = HexColor('#151515')
ACCENT = HexColor('#E4572E')
WHITE = HexColor('#FFFFFF')
SHADOW = HexColor('#D8D4CC')


def register_fonts():
    registered = pdfmetrics.getRegisteredFontNames()
    if 'PlexBold' not in registered:
        pdfmetrics.registerFont(TTFont('PlexBold', str(ROOT / 'assets' / 'IBMPlexSans-Bold.ttf')))
    if 'PlexRegular' not in registered:
        pdfmetrics.registerFont(TTFont('PlexRegular', str(ROOT / 'assets' / 'IBMPlexSans-Regular.ttf')))


def draw_front(c):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont('PlexBold', 10)
    c.drawString(28, 538, 'ZACK! WEG DAMIT!')
    c.setFont('PlexRegular', 8)
    c.drawRightString(332, 538, 'ABO- & VERTRAGS-KILLER')
    c.setFont('PlexBold', 54)
    c.drawString(28, 462, 'ZACK!')
    c.setFillColor(ACCENT)
    c.setFont('PlexBold', 28)
    c.drawString(28, 424, 'WEG DAMIT!')
    c.setFillColor(INK)
    c.setFont('PlexRegular', 12)
    c.drawString(28, 398, 'Der Abo- & Vertrags-Killer')
    c.setFillColor(ACCENT)
    c.circle(265, 235, 88, fill=1, stroke=0)
    c.saveState()
    c.translate(165, 220)
    c.rotate(-8)
    c.setFillColor(SHADOW)
    c.rect(-91, -56, 190, 120, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setStrokeColor(INK)
    c.setLineWidth(2)
    p = c.beginPath()
    p.moveTo(-95, -60)
    p.lineTo(0, -60)
    p.lineTo(8, -35)
    p.lineTo(-4, -10)
    p.lineTo(8, 15)
    p.lineTo(-4, 40)
    p.lineTo(0, 60)
    p.lineTo(-95, 60)
    p.close()
    c.drawPath(p, fill=1, stroke=1)
    p = c.beginPath()
    p.moveTo(12, -60)
    p.lineTo(95, -60)
    p.lineTo(95, 60)
    p.lineTo(12, 60)
    p.lineTo(4, 40)
    p.lineTo(16, 15)
    p.lineTo(4, -10)
    p.lineTo(16, -35)
    p.close()
    c.drawPath(p, fill=1, stroke=1)
    c.setFillColor(INK)
    c.setFont('PlexBold', 24)
    c.drawString(-72, 12, 'ABO')
    c.setLineWidth(2)
    c.line(-72, -8, -8, -8)
    c.line(-72, -24, -24, -24)
    c.line(32, -8, 75, -8)
    c.line(32, -24, 62, -24)
    c.restoreState()
    c.setStrokeColor(INK)
    c.setLineWidth(1)
    c.line(28, 72, 332, 72)
    c.setFillColor(INK)
    c.setFont('PlexRegular', 8)
    c.drawString(28, 52, '120 SEITEN | SCHWARZ-WEISS INNENLEBEN')
    c.drawRightString(332, 52, '5 × 8 INCH')
    c.setFillColor(ACCENT)
    c.rect(28, 34, 12, 12, fill=1, stroke=0)


def draw_back(c):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont('PlexBold', 10)
    c.drawString(28, 538, 'ZACK! WEG DAMIT!')
    c.setFont('PlexBold', 42)
    c.drawString(28, 450, 'DEIN GELD.')
    c.drawString(28, 402, 'DEINE REGELN.')
    c.setFont('PlexRegular', 11)
    text = c.beginText(28, 330)
    text.setLeading(16)
    for line in ['120 Seiten mit Abo-Check,', 'Fristenkalender, Kündigungsvorlagen', 'und 30-Tage-Plan.']:
        text.textLine(line)
    c.drawText(text)
    c.setFillColor(INK)
    c.roundRect(28, 220, 250, 54, 10, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont('PlexBold', 12)
    c.drawString(40, 248, 'SCHWARZ-WEISS')
    c.drawString(40, 230, 'INNENLEBEN')
    c.setFillColor(ACCENT)
    c.circle(280, 140, 48, fill=1, stroke=0)
    c.setFillColor(PAPER)
    c.setFont('PlexBold', 24)
    c.drawCentredString(280, 130, 'ZACK!')
    c.setStrokeColor(INK)
    c.setLineWidth(1)
    c.line(28, 72, 332, 72)
    c.setFillColor(INK)
    c.setFont('PlexRegular', 8)
    c.drawString(28, 52, '120 SEITEN | SCHWARZ-WEISS INNENLEBEN')
    c.drawRightString(332, 52, '5 × 8 INCH')
    c.setFillColor(ACCENT)
    c.rect(28, 34, 12, 12, fill=1, stroke=0)


def build_cover(root=ROOT):
    register_fonts()
    pdf_path = Path(root) / 'ZACK_WEG_DAMIT_COVER.pdf'
    png_path = Path(root) / 'ZACK_WEG_DAMIT_COVER.png'
    c = canvas.Canvas(str(pdf_path), pagesize=(W, H))
    draw_front(c)
    c.showPage()
    draw_back(c)
    c.save()
    import pymupdf
    doc = pymupdf.open(str(pdf_path))
    pix = doc[0].get_pixmap(matrix=pymupdf.Matrix(2, 2), alpha=False)
    pix.save(str(png_path))
    doc.close()
    return pdf_path, png_path


if __name__ == '__main__':
    pdf_path, png_path = build_cover()
    print(f'Cover PDF: {pdf_path}')
    print(f'Cover PNG: {png_path}')
