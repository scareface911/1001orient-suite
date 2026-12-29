from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parent
W, H = 360, 576
ORANGE = HexColor('#FF4D00')
CYAN = HexColor('#00E5FF')
WHITE = HexColor('#FFFFFF')
INK = HexColor('#000000')


def register_fonts():
    registered = pdfmetrics.getRegisteredFontNames()
    if 'Anton' not in registered:
        pdfmetrics.registerFont(TTFont('Anton', str(ROOT / 'assets' / 'Anton-Regular.ttf')))
    if 'ArchivoBlack' not in registered:
        pdfmetrics.registerFont(TTFont('ArchivoBlack', str(ROOT / 'assets' / 'ArchivoBlack-Regular.ttf')))


def draw_front(c):
    c.setFillColor(ORANGE)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont('ArchivoBlack', 9)
    c.drawString(28, 538, 'DER ABO- & VERTRAGS-KILLER')
    c.setFillColor(CYAN)
    c.setFont('Anton', 110)
    c.drawCentredString(W / 2 + 4, 401, 'ZACK!')
    c.setFillColor(INK)
    c.drawCentredString(W / 2, 405, 'ZACK!')
    c.setFillColor(WHITE)
    c.setFont('Anton', 52)
    c.drawCentredString(W / 2, 335, 'WEG DAMIT!')
    c.saveState()
    c.translate(180, 190)
    c.rotate(-12)
    c.setFillColor(WHITE)
    c.setStrokeColor(INK)
    c.setLineWidth(3)
    c.rect(-95, -60, 190, 120, fill=1, stroke=1)
    c.setFillColor(INK)
    c.setFont('ArchivoBlack', 28)
    c.drawString(-72, 12, 'ABO')
    c.setLineWidth(3)
    c.line(-72, -8, 72, -8)
    c.line(-72, -24, 48, -24)
    c.setStrokeColor(ORANGE)
    c.setLineWidth(9)
    p = c.beginPath()
    p.moveTo(7, 62)
    p.lineTo(23, 32)
    p.lineTo(1, 10)
    p.lineTo(27, -12)
    p.lineTo(11, -36)
    p.lineTo(31, -62)
    c.drawPath(p, fill=0, stroke=1)
    c.setFillColor(CYAN)
    c.setStrokeColor(INK)
    c.setLineWidth(3)
    p = c.beginPath()
    p.moveTo(17, 72)
    p.lineTo(53, 72)
    p.lineTo(33, 26)
    p.lineTo(63, 26)
    p.lineTo(5, -72)
    p.lineTo(21, -20)
    p.lineTo(-9, -20)
    p.close()
    c.drawPath(p, fill=1, stroke=1)
    c.restoreState()
    c.setFillColor(INK)
    c.roundRect(28, 40, 304, 54, 12, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont('ArchivoBlack', 9)
    c.drawCentredString(W / 2, 68, '120 SEITEN | SCHWARZ-WEISS INNENLEBEN')
    c.setFont('ArchivoBlack', 8)
    c.drawCentredString(W / 2, 52, 'ALLE ABOS. FRISTEN. KÜNDIGUNGEN.')


def draw_back(c):
    c.setFillColor(CYAN)
    c.rect(0, 0, W, H, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont('Anton', 54)
    c.drawString(28, 450, 'DEIN GELD.')
    c.drawString(28, 390, 'DEINE REGELN.')
    c.setFont('ArchivoBlack', 11)
    text = c.beginText(28, 320)
    text.setLeading(16)
    for line in ['120 Seiten mit Abo-Check,', 'Fristenkalender, Kündigungsvorlagen', 'und 30-Tage-Plan.']:
        text.textLine(line)
    c.drawText(text)
    c.setFillColor(INK)
    c.roundRect(28, 220, 250, 54, 10, fill=1, stroke=0)
    c.setFillColor(WHITE)
    c.setFont('ArchivoBlack', 12)
    c.drawString(40, 248, 'SCHWARZ-WEISS')
    c.drawString(40, 230, 'INNENLEBEN')
    c.setFillColor(ORANGE)
    c.circle(280, 120, 58, fill=1, stroke=0)
    c.setFillColor(INK)
    c.setFont('Anton', 28)
    c.drawCentredString(280, 110, 'ZACK!')
    c.setFillColor(INK)
    c.setFont('ArchivoBlack', 8)
    c.drawString(28, 34, '120 SEITEN | 5 × 8 INCH')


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
