#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1001Sahne - Pocket Security Book, Edition 2027.

Erzeugt die KDP-Druckdaten im Format 5 x 8 Zoll:
  01_Innenseiten_KDP_5x8.pdf       120 Seiten, farbiges Innenleben
  02_Cover_KDP_Vollumfang_5x8.pdf  Vollumfang-Cover mit Buchrücken und Beschnitt
  03_Cover_Vorderansicht_5x8.pdf   Vorderansicht (nur Vorschau)
  04_KDP_Daten_und_Hinweise.txt    Upload-Hinweise
  Pocket_Security_Book_KDP_Paket.zip
"""

import math
import os
import zipfile

import fitz  # PyMuPDF

OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# Format und Marke
# ---------------------------------------------------------------------------
IN_W, IN_H = 360.0, 576.0            # 5 x 8 Zoll in pt
BLEED = 0.125 * 72                   # 0.125 Zoll Beschnitt
PAGE_COUNT = 120
SPINE_IN = PAGE_COUNT * 0.002252     # weißes Papier, Farbdruck (KDP-Faktor)
SPINE = SPINE_IN * 72
COVER_W = 2 * IN_W + SPINE + 2 * BLEED
COVER_H = IN_H + 2 * BLEED

BRAND = "1001Sahne"
EDITION = "EDITION 2027"
FOOT_LEFT = BRAND + " / POCKET SECURITY BOOK"

# ---------------------------------------------------------------------------
# Neon-Palette
# ---------------------------------------------------------------------------
PURPLE = (0.160, 0.035, 0.290)       # Deep Purple
YELLOW = (0.930, 1.000, 0.000)       # Neon Gelb
MAGENTA = (1.000, 0.180, 0.700)      # Neon Magenta
CYAN = (0.000, 0.900, 1.000)         # Neon Cyan
WHITE = (1.0, 1.0, 1.0)
INK = (0.13, 0.13, 0.16)
GRAY = (0.42, 0.42, 0.48)
LINE = (0.78, 0.78, 0.84)

CONTRAST = {YELLOW: PURPLE, MAGENTA: WHITE, CYAN: PURPLE, PURPLE: YELLOW}


def tint(c, f=0.14):
    return tuple(round(ci + (1.0 - ci) * f, 4) for ci in c)


# ---------------------------------------------------------------------------
# Basis-Helfer
# ---------------------------------------------------------------------------
def text_width(s, font, size):
    return fitz.get_text_length(s, fontname=font, fontsize=size)


def fit_size(s, font, size, max_w, min_size=5.0):
    while size > min_size and text_width(s, font, size) > max_w:
        size -= 0.5
    return size


def wrap(s, font, size, max_w):
    lines, cur = [], ""
    for word in s.split():
        trial = (cur + " " + word).strip()
        if text_width(trial, font, size) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def txt(page, x, y, s, size=9, font="helv", color=INK):
    page.insert_text((x, y), s, fontname=font, fontsize=size, color=color)


def txt_right(page, x_right, y, s, size=9, font="helv", color=INK):
    txt(page, x_right - text_width(s, font, size), y, s, size, font, color)


def txt_center(page, cx, y, s, size=9, font="helv", color=INK):
    txt(page, cx - text_width(s, font, size) / 2.0, y, s, size, font, color)


def write_line(page, x, y, w, color=GRAY):
    page.draw_line((x, y), (x + w, y), color=color, width=0.6)


def checkbox(page, x, y, accent, size=7):
    page.draw_rect(fitz.Rect(x, y - size, x + size, y), color=accent, width=0.9)


def header(page, section, page_no, accent):
    page.draw_rect(fitz.Rect(0, 0, IN_W, 40), color=accent, fill=accent)
    fg = CONTRAST[accent]
    txt(page, 36, 25, section.upper(), size=9, font="hebo", color=fg)
    txt_right(page, IN_W - 36, 25, "%03d" % page_no, size=9, font="hebo", color=fg)


def footer(page):
    page.draw_line((36, 546), (IN_W - 36, 546), color=LINE, width=0.7)
    txt(page, 36, 559, FOOT_LEFT, size=6.5, font="hebo", color=GRAY)
    txt_right(page, IN_W - 36, 559, "PRIVAT & SICHER", size=6.5, font="hebo", color=PURPLE)


def page_title(page, title, subtitle, accent):
    size = fit_size(title, "hebo", 19, IN_W - 72)
    txt(page, 36, 82, title, size=size, font="hebo", color=PURPLE)
    page.draw_rect(fitz.Rect(36, 90, 96, 94), color=accent, fill=accent)
    if subtitle:
        txt(page, 36, 108, subtitle, size=8.5, font="heit", color=GRAY)


def content_page(doc, section, title, subtitle, accent):
    page = doc.new_page(width=IN_W, height=IN_H)
    header(page, section, len(doc), accent)
    page_title(page, title, subtitle, accent)
    footer(page)
    return page


def info_box(page, x, y, w, title, body, accent, title_size=9.5, body_size=8.5):
    lines = wrap(body, "helv", body_size, w - 20)
    h = 26 + len(lines) * (body_size + 3) + (10 if title else 0)
    page.draw_rect(fitz.Rect(x, y, x + w, y + h), color=tint(accent, 0.45),
                   fill=tint(accent, 0.10), width=0.8)
    page.draw_rect(fitz.Rect(x, y, x + 4, y + h), color=accent, fill=accent)
    cy = y + 17
    if title:
        txt(page, x + 12, cy, title, size=title_size, font="hebo", color=PURPLE)
        cy += 16
    for line in lines:
        txt(page, x + 12, cy, line, size=body_size, font="helv", color=INK)
        cy += body_size + 3
    return y + h


def table(page, x, y, w, col_fracs, headers, rows, accent, row_h=17,
          font_size=7.5, header_h=16):
    fg = CONTRAST[accent]
    widths = [w * f for f in col_fracs]
    xs = [x]
    for cw in widths:
        xs.append(xs[-1] + cw)
    page.draw_rect(fitz.Rect(x, y, x + w, y + header_h), color=accent, fill=accent)
    for i, htext in enumerate(headers):
        txt(page, xs[i] + 4, y + header_h - 5, htext, size=font_size,
            font="hebo", color=fg)
    cy = y + header_h
    for r, row in enumerate(rows):
        fill = tint(accent, 0.10) if r % 2 == 0 else WHITE
        page.draw_rect(fitz.Rect(x, cy, x + w, cy + row_h),
                       color=LINE, fill=fill, width=0.4)
        for i, cell in enumerate(row):
            txt(page, xs[i] + 4, cy + row_h - 5, str(cell), size=font_size,
                font="helv", color=INK)
        cy += row_h
    for vx in xs[1:-1]:
        page.draw_line((vx, y), (vx, cy), color=LINE, width=0.4)
    page.draw_rect(fitz.Rect(x, y, x + w, cy), color=(0.65, 0.65, 0.72), width=0.6)
    return cy


def checklist(page, x, y, w, items, accent, with_date=False, line_h=21, size=8.5):
    cy = y
    for item in items:
        checkbox(page, x, cy - 1, accent)
        txt(page, x + 13, cy, item, size=size, font="helv", color=INK)
        if with_date:
            txt_right(page, x + w, cy - 8, "Datum", size=6, font="helv", color=GRAY)
            write_line(page, x + w - 64, cy + 2, 64)
        cy += line_h
    return cy


def note_lines(page, x, y, w, n=14, accent=CYAN, line_h=27):
    cy = y
    for _ in range(n):
        page.draw_rect(fitz.Rect(x, cy - 5, x + 3, cy - 2), color=accent, fill=accent)
        write_line(page, x + 10, cy, w - 10, color=LINE)
        cy += line_h
    return cy


def shield(page, cx, cy, w, h, fill, check_color):
    pts = [
        fitz.Point(cx - w / 2, cy - h / 2),
        fitz.Point(cx + w / 2, cy - h / 2),
        fitz.Point(cx + w / 2, cy + h * 0.08),
        fitz.Point(cx, cy + h / 2),
        fitz.Point(cx - w / 2, cy + h * 0.08),
    ]
    sh = page.new_shape()
    sh.draw_polyline(pts + [pts[0]])
    sh.finish(color=fill, fill=fill, width=1)
    sh.commit()
    page.draw_line((cx - w * 0.22, cy - h * 0.02), (cx - w * 0.05, cy + h * 0.16),
                   color=check_color, width=5)
    page.draw_line((cx - w * 0.05, cy + h * 0.16), (cx + w * 0.26, cy - h * 0.20),
                   color=check_color, width=5)


def starburst(page, cx, cy, r_out, r_in, points, fill):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append(fitz.Point(cx + r * math.cos(a), cy + r * math.sin(a)))
    sh = page.new_shape()
    sh.draw_polyline(pts + [pts[0]])
    sh.finish(color=fill, fill=fill)
    sh.commit()


def brand_mark(page, x, y, size=18, on_dark=True):
    page.draw_rect(fitz.Rect(x, y - size + 3, x + size * 0.55, y + 3),
                   color=CYAN, fill=CYAN)
    txt(page, x + size * 0.75, y, BRAND, size=size, font="hebo",
        color=YELLOW if on_dark else PURPLE)


# ---------------------------------------------------------------------------
# Interior: Einzelelemente
# ---------------------------------------------------------------------------
def password_entry(page, x, y, w, num, accent):
    h = 128
    page.draw_rect(fitz.Rect(x, y, x + w, y + h), color=tint(accent, 0.5),
                   fill=WHITE, width=0.8)
    page.draw_rect(fitz.Rect(x, y, x + w, y + 16), color=accent,
                   fill=tint(accent, 0.18))
    txt(page, x + 6, y + 11.5, "WEBSITE / SERVICE", size=7, font="hebo", color=PURPLE)
    write_line(page, x + 92, y + 12, w - 92 - 40)
    txt_right(page, x + w - 6, y + 11.5, "#%03d" % num, size=8, font="hebo", color=PURPLE)
    lx, lw = x + 6, w - 12

    def field(label, fy):
        txt(page, lx, fy, label, size=6.3, font="hebo", color=GRAY)
        write_line(page, lx, fy + 4, lw)

    field("BENUTZERNAME / E-MAIL", y + 34)
    field("PASSWORD", y + 58)
    third = lw / 3.0
    for i, lab in enumerate(["ZULETZT GEÄNDERT", "2FA AKTIVIERT", "KATEGORIE"]):
        fx = lx + i * third
        txt(page, fx, y + 82, lab, size=6.3, font="hebo", color=GRAY)
        write_line(page, fx, y + 86, third - 6)
    field("ANMERKUNGEN", y + 106)
    return y + h


def code_block(page, x, y, w, num, accent):
    h = 98
    page.draw_rect(fitz.Rect(x, y, x + w, y + h), color=tint(accent, 0.5),
                   fill=WHITE, width=0.8)
    page.draw_rect(fitz.Rect(x, y, x + w, y + 16), color=accent, fill=accent)
    txt(page, x + 6, y + 11.5, "WIEDERHERSTELLUNGS-CODE #%03d" % num,
        size=7.5, font="hebo", color=CONTRAST[accent])
    txt(page, x + 6, y + 36, "CODE", size=6.3, font="hebo", color=GRAY)
    write_line(page, x + 6, y + 40, w - 12)
    txt(page, x + 6, y + 66, "Konto / Datum", size=6.3, font="hebo", color=GRAY)
    write_line(page, x + 6, y + 70, w - 12)
    return y + h


def person_block(page, x, y, w, num, accent):
    txt(page, x, y, "Vertrauensperson Nr. %d" % num, size=10, font="hebo", color=PURPLE)
    page.draw_rect(fitz.Rect(x, y + 5, x + 40, y + 8), color=accent, fill=accent)
    cy = y + 26
    for label in ["Name", "Beziehung", "Telefon", "E-Mail", "Hat Zugriff auf"]:
        txt(page, x, cy, label, size=7, font="hebo", color=GRAY)
        write_line(page, x + 80, cy, w - 80)
        cy += 24
    return cy


# ---------------------------------------------------------------------------
# Interior: Seiten
# ---------------------------------------------------------------------------
TOC_ROWS = [
    ("Sicherheitshinweis", "02", "Wichtige Konten", "41"),
    ("Schnellstart", "04", "Wiederherstellungscodes", "42-51"),
    ("Passwortsicherheit", "05", "Prüfprotokoll", "52-61"),
    ("2FA & Wiederherstellung", "06", "Notizen & Erinnerungen", "62-81"),
    ("Kategorieübersicht", "07", "Sicherheits-Checklisten", "82-91"),
    ("Meine Passwörter", "08-34", "Index", "92-101"),
    ("Abonnements", "35-36", "Kategorie-Teiler", "102-105"),
    ("Meine Geräte", "37-38", "Notizseiten", "106-117"),
    ("Notfallkontakte", "39-40", "Impressum & Notfallplan", "118-119"),
]

CHECKLISTS = [
    ("Monatliche Sicherheits-Routine",
     ["Passwort-Änderungen prüfen", "2FA-Status kontrollieren", "Gerätezugriff prüfen",
      "Backups kontrollieren", "Abonnements prüfen", "Notfallkontakte aktualisieren",
      "Index ergänzen", "Datum notiert"]),
    ("Passwort-Audit",
     ["Einzigartige Passwörter?", "Lange Passphrasen?", "Alte Konten entfernt?",
      "Keine Wiederverwendung?", "Passwort-Manager genutzt?", "Änderungsdaten notiert?",
      "Starke Passwörter?", "Nächster Termin notiert?"]),
    ("2FA-Kontrolle",
     ["E-Mail geschützt?", "Banking geschützt?", "Social Media geschützt?",
      "Cloud geschützt?", "Backup-Codes sicher?", "Geräte vertrauenswürdig?",
      "Wiederherstellung getestet?", "Nächster Check notiert?"]),
    ("Geräte-Check",
     ["Smartphone gesichert?", "Laptop gesichert?", "Tablet gesichert?",
      "Smart-TV gesichert?", "Automatische Anmeldung?", "Familienzugriff?",
      "Verlorene Geräte?", "Sicherheitsdatum?"]),
    ("Backup & Wiederherstellung",
     ["Recovery-Codes sicher?", "Backup-Kontakte bekannt?", "Wichtige Konten notiert?",
      "Passwort-Manager Backup?", "Notfallplan aktualisiert?", "Zugriff getestet?",
      "Codes nicht offen?", "Datum notiert?"]),
    ("Notfallvorsorge",
     ["Vertrauensperson?", "Wichtige Konten?", "Bankzugänge?", "E-Mail-Zugang?",
      "Versicherung?", "Recovery-Codes?", "Zugriff dokumentieren?", "Regelmäßig prüfen?"]),
    ("Abonnement-Check",
     ["Kosten im Blick?", "Verlängerungsdaten?", "Gekündigte Abos?",
      "Familienfreigaben?", "Cloud-Speicher?", "Software-Lizenzen?",
      "Monatssumme?", "Nächster Check?"]),
    ("Kategorie-Pflege",
     ["Banking sortiert?", "Arbeit sortiert?", "Shopping sortiert?", "Soziales sortiert?",
      "Abos sortiert?", "Index aktualisiert?", "Teiler genutzt?", "Datum notiert?"]),
    ("Familien-Sicherheit",
     ["Gemeinsame Konten?", "Geräte freigegeben?", "Notfallkontakte?", "Kindersicherung?",
      "Passwort-Regeln?", "2FA für alle?", "Zugriff dokumentiert?", "Nächster Check?"]),
    ("Quartals-Check",
     ["Passwörter geprüft?", "2FA geprüft?", "Geräte geprüft?", "Backups geprüft?",
      "Notfallplan geprüft?", "Abos geprüft?", "Index aktualisiert?",
      "Nächster Quartalscheck?"]),
]

CATEGORIES = [
    ("BANKING", "Finanzen und Verträge"),
    ("ARBEIT", "Business und Software"),
    ("SHOPPING", "Online-Konten"),
    ("SONSTIGES", "Alles Weitere"),
]


def build_title_page(doc):
    page = doc.new_page(width=IN_W, height=IN_H)
    page.draw_rect(fitz.Rect(0, 0, IN_W, IN_H), color=PURPLE, fill=PURPLE)
    page.draw_rect(fitz.Rect(0, 0, IN_W, 10), color=YELLOW, fill=YELLOW)
    page.draw_rect(fitz.Rect(0, IN_H - 10, IN_W, IN_H), color=MAGENTA, fill=MAGENTA)
    starburst(page, IN_W - 40, 66, 34, 26, 10, MAGENTA)
    txt_center(page, IN_W - 40, 62, "EDITION", size=8, font="hebo", color=YELLOW)
    txt_center(page, IN_W - 40, 73, "2027", size=8, font="hebo", color=YELLOW)
    brand_mark(page, 36, 56, size=20)
    txt(page, 36, 74, "POCKET SECURITY SYSTEM", size=8, font="hebo", color=CYAN)
    shield(page, IN_W - 66, 168, 74, 92, CYAN, PURPLE)
    title_size = fit_size("PASSWORT", "hebo", 44, 210)
    txt(page, 36, 170, "PASSWORT", size=title_size, font="hebo", color=YELLOW)
    txt(page, 36, 222, "BUCH", size=title_size, font="hebo", color=YELLOW)
    page.draw_rect(fitz.Rect(36, 238, 156, 244), color=MAGENTA, fill=MAGENTA)
    txt(page, 36, 270, "Ihr kompakter Begleiter für sichere Routinen,",
        size=9.5, font="helv", color=WHITE)
    txt(page, 36, 284, "Konten und Notfallinformationen.", size=9.5, font="helv", color=WHITE)
    y = 330
    for label in ["81 Passwort-Einträge", "Abonnements und Geräte im Blick",
                  "Notfallkontakte und Wiederherstellung", "Index, Checklisten und Notizseiten"]:
        page.draw_rect(fitz.Rect(36, y - 6, 42, y), color=CYAN, fill=CYAN)
        txt(page, 50, y, label, size=9, font="helv", color=WHITE)
        y += 22
    page.draw_rect(fitz.Rect(36, 452, 324, 480), color=YELLOW, fill=YELLOW)
    txt(page, 48, 470, "120 SEITEN / 5 x 8 ZOLL", size=11, font="hebo", color=PURPLE)
    txt_right(page, 312, 470, EDITION, size=9, font="hebo", color=PURPLE)
    txt(page, 36, 520, "Sicherheit. Aber geil.", size=15, font="hebi", color=MAGENTA)
    txt(page, 36, 550, "PRIVAT & SICHER", size=8, font="hebo", color=CYAN)
    txt_right(page, IN_W - 36, 550, FOOT_LEFT, size=6.5, font="hebo", color=WHITE)
    return page


def build_notice_page(doc):
    page = content_page(doc, "Sicherheit", "Sicherheitshinweis",
                        "Vertraulichkeit hat Priorität.", MAGENTA)
    y = info_box(page, 36, 126, IN_W - 72, "Dieses Buch enthält sensible Daten.",
                 "Bewahren Sie es verschlossen auf, geben Sie es nicht weiter und "
                 "schützen Sie es vor fremden Blicken.", MAGENTA)
    y += 18
    blocks = [
        ("Aufbewahrung", "Legen Sie das Buch an einem sicheren, trockenen Ort ab. "
         "Nicht offen und nicht im Auto liegen lassen."),
        ("Zugriff", "Geben Sie Zugang nur an vertrauenswürdige Personen weiter. "
         "Dokumentieren Sie den Zugriff im Notfallplan."),
        ("Ergänzung", "Nutzen Sie zusätzlich einen Passwort-Manager und "
         "Zwei-Faktor-Authentifizierung für wichtige Konten."),
    ]
    for title, body in blocks:
        txt(page, 36, y, title, size=10, font="hebo", color=PURPLE)
        page.draw_rect(fitz.Rect(36, y + 5, 76, y + 8), color=MAGENTA, fill=MAGENTA)
        cy = y + 24
        for line in wrap(body, "helv", 8.5, IN_W - 72):
            txt(page, 36, cy, line, size=8.5, font="helv", color=INK)
            cy += 12
        y = cy + 14
    return page


def build_toc_page(doc):
    page = content_page(doc, "Orientation", "Inhaltsverzeichnis",
                        "Alle Bereiche auf einen Blick.", CYAN)
    rows = [list(r) for r in TOC_ROWS]
    y = table(page, 36, 126, IN_W - 72, [0.32, 0.08, 0.42, 0.18],
              ["BEREICH", "SEITE", "BEREICH", "SEITE"], rows, CYAN, row_h=22,
              font_size=8)
    info_box(page, 36, y + 20, IN_W - 72, "Tipp",
             "Nutzen Sie die Kategorie-Teiler als schnelle Orientierung.", CYAN)
    return page


def build_quickstart_page(doc):
    page = content_page(doc, "Start", "Schnellstart", "In drei Schritten organisiert.", YELLOW)
    steps = [
        ("01", "Konten erfassen", "Tragen Sie Website, Benutzername und Passwort in die "
         "nummerierten Einträge ein."),
        ("02", "Sicherheit markieren", "Notieren Sie das Änderungsdatum, die Kategorie "
         "und ob 2FA aktiviert ist."),
        ("03", "Regelmäßig prüfen", "Nutzen Sie das Prüfprotokoll und die Checklisten "
         "für feste Sicherheitsroutinen."),
    ]
    y = 136
    for num, title, body in steps:
        page.draw_circle((52, y - 4), 15, color=YELLOW, fill=YELLOW)
        txt_center(page, 52, y, num, size=11, font="hebo", color=PURPLE)
        txt(page, 80, y - 8, title, size=11, font="hebo", color=PURPLE)
        cy = y + 8
        for line in wrap(body, "helv", 8.5, IN_W - 72 - 44):
            txt(page, 80, cy, line, size=8.5, font="helv", color=INK)
            cy += 12
        y = cy + 20
    info_box(page, 36, y + 6, IN_W - 72, "Sicherheitsprinzip",
             "Ein individuelles Passwort pro Konto. Zwei-Faktor-Authentifizierung "
             "wo immer möglich.", YELLOW)
    return page


def build_password_safety_page(doc):
    page = content_page(doc, "Wissen", "Passwortsicherheit",
                        "Starke Passwörter. Klare Routinen.", CYAN)
    txt(page, 36, 136, "Starke Passwörter", size=10.5, font="hebo", color=PURPLE)
    y = checklist(page, 36, 156, IN_W - 72,
                  ["Mindestens 12 Zeichen", "Groß- und Kleinbuchstaben",
                   "Zahlen und Symbole mischen", "Passphrasen verwenden",
                   "Jedes Konto einzigartig"], CYAN, line_h=20)
    y += 14
    txt(page, 36, y, "Häufige Fehler", size=10.5, font="hebo", color=PURPLE)
    y = checklist(page, 36, y + 20, IN_W - 72,
                  ["Namen oder Geburtstage", "Einfache Zahlenfolgen",
                   'Wörter wie "Passwort"', "Wiederverwendung", "Öffentliche Computer"],
                  MAGENTA, line_h=20)
    info_box(page, 36, y + 16, IN_W - 72, "MERKMAL",
             "Länge schlägt komplexer Tricks. Ein langes, einzigartiges Passwort ist "
             "besser als ein kurzes Passwort mit vielen Sonderzeichen. Aktivieren Sie "
             "zusätzlich 2FA.", CYAN)
    return page


def build_2fa_page(doc):
    page = content_page(doc, "Wissen", "2FA & Wiederherstellung",
                        "Zusätzliche Sicherheit für Ihre Konten.", MAGENTA)
    blocks = [
        ("Was ist 2FA?", "Ein zusätzlicher Sicherheitsschritt nach dem Passwort, "
         "beispielsweise ein Code aus einer Authenticator-App."),
        ("Beste Methode", "Authenticator-Apps oder Sicherheitsschlüssel sind meist "
         "besser als SMS-Codes. Aktivieren Sie 2FA bei E-Mail, Banking und Shopping."),
        ("Backup-Codes", "Bewahren Sie Wiederherstellungscodes an einem sicheren Ort "
         "auf. Dokumentieren Sie sie in den dafür vorgesehenen Seiten."),
        ("Wichtig", "Verlieren Sie keinen Backup-Code nur im Kopf. Notieren Sie ihn "
         "verschlüsselt oder physisch gesichert."),
    ]
    y = 136
    for title, body in blocks:
        txt(page, 36, y, title, size=10.5, font="hebo", color=PURPLE)
        page.draw_rect(fitz.Rect(36, y + 5, 76, y + 8), color=MAGENTA, fill=MAGENTA)
        cy = y + 24
        for line in wrap(body, "helv", 8.5, IN_W - 72):
            txt(page, 36, cy, line, size=8.5, font="helv", color=INK)
            cy += 12
        y = cy + 18
    return page


def build_categories_overview_page(doc):
    page = content_page(doc, "Organisation", "Kategorieübersicht",
                        "Ihre Konten strukturiert im Blick.", YELLOW)
    cats = [("BANKING", "Finanzen"), ("ARBEIT", "Business"), ("SHOPPING", "Online"),
            ("SOZIALES", "Community"), ("ABOS", "Wiederkehrend"), ("SONSTIGES", "Weiteres")]
    accents = [YELLOW, CYAN, MAGENTA, YELLOW, CYAN, MAGENTA]
    bw, bh = (IN_W - 72 - 12) / 2.0, 108
    for i, (name, sub) in enumerate(cats):
        cx = 36 + (i % 2) * (bw + 12)
        cy = 126 + (i // 2) * (bh + 12)
        page.draw_rect(fitz.Rect(cx, cy, cx + bw, cy + bh), color=tint(accents[i], 0.5),
                       fill=tint(accents[i], 0.10), width=0.8)
        page.draw_rect(fitz.Rect(cx, cy, cx + bw, cy + 20), color=accents[i], fill=accents[i])
        txt(page, cx + 8, cy + 14, name, size=9.5, font="hebo", color=CONTRAST[accents[i]])
        txt(page, cx + 8, cy + 40, sub, size=8, font="heit", color=GRAY)
        txt(page, cx + 8, cy + 66, "Anzahl / Seite:", size=7.5, font="hebo", color=GRAY)
        write_line(page, cx + 8, cy + 84, bw - 16)
    return page


def build_password_pages(doc):
    num = 0
    for p in range(27):
        first, last = num + 1, num + 3
        page = content_page(doc, "Meine Passwörter", "Meine Passwörter",
                            "Einträge %03d - %03d" % (first, last), CYAN)
        y = 126
        for _ in range(3):
            num += 1
            y = password_entry(page, 36, y, IN_W - 72, num, CYAN) + 10
    assert num == 81


def build_subscription_pages(doc):
    first = ["Netflix", "Spotify", "Amazon Prime", "Disney+", "HBO Max", "Apple Music",
             "YouTube Premium", "Cloud-Speicher", "Fitnessstudio", "Software",
             "Nachrichten", "Andere"]
    for p in range(2):
        title = "Abonnement-Tracker" if p == 0 else "Abonnement-Tracker II"
        page = content_page(doc, "Abonnements", title,
                            "Wiederkehrende Kosten im Blick.", MAGENTA)
        names = first if p == 0 else ["Weitere %02d" % i for i in range(1, 13)]
        rows = [[n, "", "", ""] for n in names]
        y = table(page, 36, 126, IN_W - 72, [0.34, 0.22, 0.24, 0.20],
                  ["SERVICE", "MONATLICH", "VERLÄNGERUNG", "GEKÜNDIGT"], rows,
                  MAGENTA, row_h=24, font_size=8)
        txt(page, 36, y + 30, "Monatlicher Gesamtbetrag", size=9, font="hebo", color=PURPLE)
        write_line(page, 36, y + 48, IN_W - 72)


def build_devices_pages(doc):
    first = ["iPhone", "MacBook", "iPad", "Arbeitslaptop", "Android-Smartphone",
             "Desktop-PC", "Smart-TV", "Andere"]
    for p in range(2):
        title = "Meine Geräte" if p == 0 else "Meine Geräte II"
        page = content_page(doc, "Geräte", title,
                            "Welche Geräte greifen auf welche Konten zu?", YELLOW)
        names = first if p == 0 else ["Weitere %02d" % i for i in range(1, 9)]
        rows = [[n, "", "", ""] for n in names]
        y = table(page, 36, 126, IN_W - 72, [0.30, 0.18, 0.26, 0.26],
                  ["GERÄT", "TYP", "SERIAL / ID", "KONTEN"], rows, YELLOW,
                  row_h=22, font_size=8)
        txt(page, 36, y + 28, "Sicherheitshinweise", size=10, font="hebo", color=PURPLE)
        checklist(page, 36, y + 48, IN_W - 72,
                  ["Automatische Anmeldung prüfen", "Familienzugriff dokumentieren",
                   "Letzte Sicherheitsprüfung notieren"], YELLOW, line_h=20)


def build_emergency_contacts_pages(doc):
    for p in range(2):
        title = "Notfallkontakte" if p == 0 else "Notfallkontakte II"
        page = content_page(doc, "Notfall", title, "", MAGENTA)
        y = 136
        for i in range(2):
            y = person_block(page, 36, y, IN_W - 72, p * 2 + i + 1, MAGENTA) + 22


def build_important_accounts_page(doc):
    page = content_page(doc, "Notfall", "Wichtige Konten",
                        "Priorisierte Zugänge und Wiederherstellung.", CYAN)
    names = ["Hauptbankkonto", "Sparkonto", "Kreditkartenunternehmen", "Anlagekonto",
             "Versicherungsanbieter", "Primäre E-Mail", "Passwort-Manager", "Sonstiges"]
    rows = [[n, "", ""] for n in names]
    y = table(page, 36, 126, IN_W - 72, [0.36, 0.30, 0.34],
              ["KONTO", "BENUTZERNAME", "WIEDERHERSTELLUNG"], rows, CYAN,
              row_h=22, font_size=8)
    info_box(page, 36, y + 20, IN_W - 72, "Priorität",
             "Beginnen Sie mit E-Mail und Banking. Diese Konten sind häufig der "
             "Schlüssel zu anderen Zugängen.", CYAN)


def build_recovery_code_pages(doc):
    num = 0
    for p in range(10):
        first, last = num + 1, num + 4
        page = content_page(doc, "Wiederherstellung", "Wiederherstellungscodes",
                            "Codes %03d - %03d" % (first, last), PURPLE)
        y = 126
        for _ in range(4):
            num += 1
            y = code_block(page, 36, y, IN_W - 72, num, PURPLE) + 8
    assert num == 40


def build_log_pages(doc):
    for p in range(10):
        page = content_page(doc, "Prüfprotokoll", "Prüfprotokoll",
                            "Regelmäßige Kontrollen dokumentieren.", YELLOW)
        rows = [["", "", "", ""] for _ in range(6)]
        y = table(page, 36, 126, IN_W - 72, [0.18, 0.30, 0.26, 0.26],
                  ["DATUM", "KONTO / BEREICH", "AKTION", "NÄCHSTE PRÜFUNG"], rows,
                  YELLOW, row_h=26, font_size=8)
        txt(page, 36, y + 30, "Beobachtung", size=9, font="hebo", color=PURPLE)
        write_line(page, 36, y + 50, IN_W - 72)
        write_line(page, 36, y + 74, IN_W - 72)


def build_notes_pages(doc):
    for p in range(20):
        page = content_page(doc, "Notizen", "Notizen & Erinnerungen",
                            "Seite %02d / Sicherheitsfragen, Codes, Ideen" % (p + 1), CYAN)
        note_lines(page, 36, 140, IN_W - 72, n=14, accent=CYAN)


def build_checklist_pages(doc):
    for title, items in CHECKLISTS:
        page = content_page(doc, "Checklisten", title,
                            "Häkchen setzen und Datum notieren.", MAGENTA)
        checklist(page, 36, 140, IN_W - 72, items, MAGENTA, with_date=True, line_h=34)


def build_index_pages(doc):
    for p in range(10):
        first, last = p * 14 + 1, p * 14 + 14
        page = content_page(doc, "Index", "Index",
                            "Einträge %03d - %03d" % (first, last), CYAN)
        rows = [["#%03d" % n, "", ""] for n in range(first, last + 1)]
        table(page, 36, 126, IN_W - 72, [0.14, 0.66, 0.20],
              ["#", "KONTO / SERVICE", "SEITE"], rows, CYAN, row_h=21, font_size=8)


def build_divider_page(doc, num, name, sub, bg):
    page = doc.new_page(width=IN_W, height=IN_H)
    page.draw_rect(fitz.Rect(0, 0, IN_W, IN_H), color=bg, fill=bg)
    fg = CONTRAST[bg]
    txt(page, 36, 60, BRAND.upper() + " / KATEGORIE", size=8, font="hebo", color=fg)
    txt(page, 36, 250, "%02d" % num, size=88, font="hebo", color=fg)
    page.draw_rect(fitz.Rect(36, 268, 156, 274), color=fg, fill=fg)
    txt(page, 36, 316, name, size=fit_size(name, "hebo", 30, IN_W - 72),
        font="hebo", color=fg)
    txt(page, 36, 340, sub, size=11, font="heit", color=fg)
    footer_color = fg
    page.draw_line((36, 546), (IN_W - 36, 546), color=footer_color, width=0.7)
    txt(page, 36, 559, FOOT_LEFT, size=6.5, font="hebo", color=footer_color)
    txt_right(page, IN_W - 36, 559, "PRIVAT & SICHER", size=6.5, font="hebo", color=footer_color)
    return page


def build_divider_pages(doc):
    bgs = [YELLOW, MAGENTA, CYAN, PURPLE]
    for i, (name, sub) in enumerate(CATEGORIES):
        build_divider_page(doc, i + 1, name, sub, bgs[i])


def build_notepages(doc):
    for _ in range(12):
        page = content_page(doc, "Notizseiten", "Notizseiten",
                            "Freie Fläche für Ihre Notizen.", YELLOW)
        note_lines(page, 36, 140, IN_W - 72, n=14, accent=YELLOW)


def build_imprint_page(doc):
    page = content_page(doc, "Impressum", "Impressum", "Pocket Security Book.", PURPLE)
    shield(page, IN_W - 66, 158, 56, 70, CYAN, PURPLE)
    brand_mark(page, 36, 142, size=16, on_dark=False)
    rows = [
        ("TITEL", "Passwortbuch - Pocket Security Book"),
        ("EDITION", "Edition 2027"),
        ("FORMAT", "5 x 8 Zoll / Taschenformat"),
        ("UMFANG", "120 Seiten"),
        ("INNENLEBEN", "Farbe auf weißem Papier"),
        ("COVER", "Vollumfang mit 0.125 Zoll Beschnitt"),
        ("HERAUSGEBER", BRAND),
    ]
    y = 200
    for label, value in rows:
        txt(page, 36, y, label, size=7.5, font="hebo", color=PURPLE)
        txt(page, 130, y, value, size=9, font="helv", color=INK)
        page.draw_line((36, y + 8), (IN_W - 36, y + 8), color=LINE, width=0.5)
        y += 26
    txt(page, 36, y + 26, BRAND, size=13, font="hebo", color=PURPLE)
    txt(page, 36, y + 40, "POCKET SECURITY SYSTEM", size=7.5, font="hebo", color=GRAY)
    note = ("© " + BRAND + ". Nur für den persönlichen Gebrauch. Diese Vorlage ersetzt "
            "keine professionelle Sicherheitsberatung.")
    cy = y + 66
    for line in wrap(note, "helv", 7.5, IN_W - 72):
        txt(page, 36, cy, line, size=7.5, font="helv", color=GRAY)
        cy += 10


def build_emergency_plan_page(doc):
    page = content_page(doc, "Notfall", "Notfallplan",
                        "Für den Fall, dass der Zugriff nicht möglich ist.", MAGENTA)
    blocks = [
        ("Vertrauensperson", "Name und Kontakt"),
        ("Wichtige Konten", "E-Mail, Banking, Passwort-Manager"),
        ("Wiederherstellung", "Codes und Backup-Ort"),
        ("Sicherheitsstatus", "Datum der letzten Prüfung"),
    ]
    y = 136
    for title, sub in blocks:
        txt(page, 36, y, title, size=10.5, font="hebo", color=PURPLE)
        txt(page, 36, y + 14, sub, size=8, font="heit", color=GRAY)
        write_line(page, 36, y + 34, IN_W - 72)
        write_line(page, 36, y + 56, IN_W - 72)
        y += 84


def build_back_page(doc):
    page = doc.new_page(width=IN_W, height=IN_H)
    page.draw_rect(fitz.Rect(0, 0, IN_W, IN_H), color=PURPLE, fill=PURPLE)
    page.draw_rect(fitz.Rect(0, 0, IN_W, 10), color=CYAN, fill=CYAN)
    page.draw_rect(fitz.Rect(0, IN_H - 10, IN_W, IN_H), color=YELLOW, fill=YELLOW)
    brand_mark(page, 36, 60, size=18)
    shield(page, IN_W / 2, 190, 92, 114, CYAN, PURPLE)
    txt_center(page, IN_W / 2, 320, "Bleiben Sie sicher.", size=19, font="hebo", color=YELLOW)
    txt_center(page, IN_W / 2, 346, "Bleiben Sie organisiert.", size=13, font="heit", color=WHITE)
    txt_center(page, IN_W / 2, 392, "Sicherheit. Aber geil.", size=14, font="hebi", color=MAGENTA)
    page.draw_rect(fitz.Rect(96, 428, 264, 452), color=MAGENTA, fill=MAGENTA)
    txt_center(page, IN_W / 2, 444, EDITION, size=10, font="hebo", color=WHITE)
    txt_center(page, IN_W / 2, 500, BRAND + " / POCKET SECURITY BOOK", size=8,
               font="hebo", color=CYAN)
    txt_center(page, IN_W / 2, 550, "PRIVAT & SICHER", size=8, font="hebo", color=WHITE)
    return page


def build_interior(path):
    doc = fitz.open()
    build_title_page(doc)
    build_notice_page(doc)
    build_toc_page(doc)
    build_quickstart_page(doc)
    build_password_safety_page(doc)
    build_2fa_page(doc)
    build_categories_overview_page(doc)
    build_password_pages(doc)          # 8-34
    build_subscription_pages(doc)      # 35-36
    build_devices_pages(doc)           # 37-38
    build_emergency_contacts_pages(doc)  # 39-40
    build_important_accounts_page(doc)   # 41
    build_recovery_code_pages(doc)     # 42-51
    build_log_pages(doc)               # 52-61
    build_notes_pages(doc)             # 62-81
    build_checklist_pages(doc)         # 82-91
    build_index_pages(doc)             # 92-101
    build_divider_pages(doc)           # 102-105
    build_notepages(doc)               # 106-117
    build_imprint_page(doc)            # 118
    build_emergency_plan_page(doc)     # 119
    build_back_page(doc)               # 120
    assert len(doc) == PAGE_COUNT, "Interior hat %d statt %d Seiten" % (len(doc), PAGE_COUNT)
    doc.save(path, garbage=4, deflate=True)
    doc.close()


# ---------------------------------------------------------------------------
# Cover
# ---------------------------------------------------------------------------
def draw_front(page, ox, oy):
    """Vorderseite; (ox, oy) = linker oberer Eckpunkt des 5x8-Zoll-Bereichs."""
    page.draw_rect(fitz.Rect(ox, oy, ox + IN_W, oy + IN_H), color=PURPLE, fill=PURPLE)
    page.draw_rect(fitz.Rect(ox, oy, ox + IN_W, oy + 8), color=YELLOW, fill=YELLOW)
    brand_mark(page, ox + 30, oy + 52, size=19)
    txt(page, ox + 30, oy + 70, "POCKET SECURITY SYSTEM", size=7.5, font="hebo", color=CYAN)
    starburst(page, ox + 292, oy + 66, 40, 31, 12, MAGENTA)
    txt_center(page, ox + 292, oy + 60, "MUST-", size=10, font="hebo", color=YELLOW)
    txt_center(page, ox + 292, oy + 74, "HAVE", size=10, font="hebo", color=YELLOW)
    shield(page, ox + 278, oy + 208, 80, 100, CYAN, PURPLE)
    title_size = fit_size("PASSWORT", "hebo", 42, 190)
    txt(page, ox + 30, oy + 176, "PASSWORT", size=title_size, font="hebo", color=YELLOW)
    txt(page, ox + 30, oy + 224, "BUCH", size=title_size, font="hebo", color=YELLOW)
    page.draw_rect(fitz.Rect(ox + 30, oy + 238, ox + 140, oy + 244), color=MAGENTA, fill=MAGENTA)
    txt(page, ox + 30, oy + 272, "Sicherheit. Aber geil.", size=15, font="hebi", color=MAGENTA)
    sub = "Ihr kompakter Begleiter für sichere Routinen, Konten und Notfallinformationen."
    cy = oy + 300
    for line in wrap(sub, "helv", 9, 200):
        txt(page, ox + 30, cy, line, size=9, font="helv", color=WHITE)
        cy += 12
    for i, bar_color in enumerate([YELLOW, MAGENTA, CYAN]):
        page.draw_rect(fitz.Rect(ox + 30 + i * 44, oy + 356, ox + 30 + i * 44 + 36, oy + 364),
                       color=bar_color, fill=bar_color)
    page.draw_circle((ox + 282, oy + 420), 46, color=CYAN, width=2)
    shield(page, ox + 282, oy + 420, 44, 56, MAGENTA, YELLOW)
    page.draw_rect(fitz.Rect(ox, oy + IN_H - 56, ox + IN_W, oy + IN_H), color=YELLOW, fill=YELLOW)
    txt(page, ox + 30, oy + IN_H - 32, "120 SEITEN / 5 x 8 ZOLL", size=10.5,
        font="hebo", color=PURPLE)
    txt_right(page, ox + IN_W - 30, oy + IN_H - 32, EDITION, size=9, font="hebo", color=PURPLE)
    txt(page, ox + 30, oy + IN_H - 14, "PRIVAT & SICHER", size=7, font="hebo", color=PURPLE)


def draw_back(page, ox, oy):
    """Rückseite; (ox, oy) = linker oberer Eckpunkt des 5x8-Zoll-Bereichs."""
    brand_mark(page, ox + 36, oy + 56, size=18)
    txt(page, ox + 36, oy + 118, "SICHERHEIT", size=25, font="hebo", color=WHITE)
    txt(page, ox + 36, oy + 150, "IN IHRER", size=25, font="hebo", color=WHITE)
    txt(page, ox + 36, oy + 182, "TASCHE.", size=25, font="hebo", color=YELLOW)
    txt(page, ox + 36, oy + 214, "Sicherheit. Aber geil.", size=13, font="hebi", color=MAGENTA)
    desc = "Das kompakte Passwortbuch für klare Strukturen, sichere Routinen und einen ruhigen Kopf."
    cy = oy + 244
    for line in wrap(desc, "helv", 9, IN_W - 72):
        txt(page, ox + 36, cy, line, size=9, font="helv", color=WHITE)
        cy += 12
    cy += 12
    for item in ["81 Passwort-Einträge", "Abonnements und Geräte im Blick",
                 "Notfallkontakte und Wiederherstellung", "Index, Checklisten und Notizseiten"]:
        page.draw_rect(fitz.Rect(ox + 36, cy - 6, ox + 42, cy), color=CYAN, fill=CYAN)
        txt(page, ox + 50, cy, item, size=9, font="helv", color=WHITE)
        cy += 20
    page.draw_rect(fitz.Rect(ox + 36, cy + 10, ox + 176, cy + 34), color=MAGENTA, fill=MAGENTA)
    txt(page, ox + 48, cy + 28, EDITION, size=10, font="hebo", color=WHITE)
    # Freigehaltene Barcode-Fläche (2 x 1.2 Zoll) unten rechts
    page.draw_rect(fitz.Rect(ox + IN_W - 18 - 144, oy + IN_H - 18 - 86.4,
                             ox + IN_W - 18, oy + IN_H - 18), color=WHITE, fill=WHITE)


def draw_spine(page, x, y, w, h):
    page.draw_rect(fitz.Rect(x, y, x + w, y + h), color=PURPLE, fill=PURPLE)
    page.draw_rect(fitz.Rect(x, y, x + w, y + 60), color=MAGENTA, fill=MAGENTA)
    page.draw_rect(fitz.Rect(x, y + h - 60, x + w, y + h), color=CYAN, fill=CYAN)
    cx = x + w / 2
    label = "PASSWORTBUCH / " + BRAND.upper() + " / " + EDITION
    length = text_width(label, "hebo", 7)
    page.insert_text((cx + 2.5, y + h / 2 + length / 2), label,
                     fontname="hebo", fontsize=7, color=YELLOW, rotate=90)


def build_covers(full_path, front_path):
    doc = fitz.open()
    page = doc.new_page(width=COVER_W, height=COVER_H)
    page.draw_rect(fitz.Rect(0, 0, COVER_W, COVER_H), color=PURPLE, fill=PURPLE)
    back_x, spine_x, front_x = BLEED, BLEED + IN_W, BLEED + IN_W + SPINE
    draw_back(page, back_x, BLEED)
    draw_spine(page, spine_x, BLEED, SPINE, IN_H)
    draw_front(page, front_x, BLEED)
    doc.save(full_path, garbage=4, deflate=True)
    doc.close()

    doc = fitz.open()
    page = doc.new_page(width=IN_W, height=IN_H)
    draw_front(page, 0, 0)
    doc.save(front_path, garbage=4, deflate=True)
    doc.close()


# ---------------------------------------------------------------------------
# KDP-Hinweise und Paket
# ---------------------------------------------------------------------------
KDP_TXT = """1001SAHNE POCKET SECURITY BOOK - EDITION 2027
KDP DRUCKDATEN
=====================================

Paket:
- 01_Innenseiten_KDP_5x8.pdf
- 02_Cover_KDP_Vollumfang_5x8.pdf
- 03_Cover_Vorderansicht_5x8.pdf (nur Vorschau)

Technische Daten:
- Trim Size: 5 x 8 Zoll (12.7 x 20.32 cm)
- Innenseiten: 120 Seiten, PDF, ohne Beschnitt
- Innenseiten-Druck: Farbe auf weißem Papier (Color Ink)
- Buchrücken: 0.27024 Zoll (6.864 mm)
- Cover: Vollumfang mit 0.125 Zoll Beschnitt rundum
- Cover-Dateigröße: 10.52024 x 8.25 Zoll (267.214 x 209.550 mm)
- Barcode-Fläche auf der Rückseite freigehalten (weiß)
- Empfohlenes Cover-Finish: matt oder glänzend

Wichtig für KDP:
1. Im KDP-Dashboard ein Paperback mit Trim Size 5 x 8 Zoll anlegen.
2. Papier: weiß; Tinte: FARBE (Color Ink) für Innenleben und Cover.
3. Die 120 Seiten als Manuscript hochladen.
4. Das Vollumfang-Cover als Cover hochladen.
5. Vor der Veröffentlichung den KDP Print Previewer prüfen.

Hinweis:
Der Buchrücken wurde mit 120 Seiten x 0.002252 Zoll berechnet
(weißes Papier, Farbdruck). Ändern sich Seitenzahl, Papier oder
Druckart, muss das Cover neu berechnet werden.
Die Vorderansicht ist nur eine Vorschau und nicht das KDP-Druckcover.
Marke: 1001Sahne - Edition 2027.
"""


def build_kdp_txt(path):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(KDP_TXT)


def build_zip(path, names):
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
        for name in names:
            zf.write(os.path.join(OUT, name), arcname=name)


# ---------------------------------------------------------------------------
# Technische Prüfung
# ---------------------------------------------------------------------------
def verify(interior_path, cover_path, front_path):
    problems = []
    doc = fitz.open(interior_path)
    if len(doc) != PAGE_COUNT:
        problems.append("Interior: %d statt %d Seiten" % (len(doc), PAGE_COUNT))
    all_text = ""
    for i, page in enumerate(doc):
        r = page.rect
        if abs(r.width - IN_W) > 0.01 or abs(r.height - IN_H) > 0.01:
            problems.append("Interior Seite %d: Format %s" % (i + 1, r))
        if doc.is_encrypted:
            problems.append("Interior verschlüsselt")
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    x0, y0, x1, y1 = span["bbox"]
                    if x0 < -1 or y0 < -1 or x1 > r.width + 1 or y1 > r.height + 1:
                        problems.append("Interior Seite %d: Text außerhalb: %r"
                                        % (i + 1, span["text"]))
        all_text += page.get_text()
    doc.close()

    doc = fitz.open(cover_path)
    r = doc[0].rect
    if abs(r.width - COVER_W) > 0.01 or abs(r.height - COVER_H) > 0.01:
        problems.append("Cover: Format %s statt %.5f x %.2f" % (r, COVER_W, COVER_H))
    all_text += doc[0].get_text()
    doc.close()

    doc = fitz.open(front_path)
    r = doc[0].rect
    if abs(r.width - IN_W) > 0.01 or abs(r.height - IN_H) > 0.01:
        problems.append("Vorderansicht: Format %s" % r)
    all_text += doc[0].get_text()
    doc.close()

    if "1001ORIENT" in all_text.upper().replace("1001SAHNE", ""):
        problems.append("Alter Markenname 1001ORIENT gefunden")
    if BRAND not in all_text:
        problems.append("Marke 1001Sahne fehlt")
    if EDITION not in all_text:
        problems.append("Edition 2027 fehlt")
    if "Sicherheit. Aber geil." not in all_text:
        problems.append("Claim fehlt")

    if problems:
        print("PRÜFUNG FEHLGESCHLAGEN:")
        for p in problems:
            print(" -", p)
        raise SystemExit(1)
    print("Prüfung OK: 120 Seiten à 360 x 576 pt, Cover %.5f x %.2f pt, "
          "Buchrücken %.5f Zoll, Marke/Edition/Claim vorhanden, "
          "kein Text außerhalb der Seiten." % (COVER_W, COVER_H, SPINE_IN))


def main():
    interior = os.path.join(OUT, "01_Innenseiten_KDP_5x8.pdf")
    cover = os.path.join(OUT, "02_Cover_KDP_Vollumfang_5x8.pdf")
    front = os.path.join(OUT, "03_Cover_Vorderansicht_5x8.pdf")
    kdp = os.path.join(OUT, "04_KDP_Daten_und_Hinweise.txt")
    archive = os.path.join(OUT, "Pocket_Security_Book_KDP_Paket.zip")

    build_interior(interior)
    build_covers(cover, front)
    build_kdp_txt(kdp)
    build_zip(archive, ["01_Innenseiten_KDP_5x8.pdf", "02_Cover_KDP_Vollumfang_5x8.pdf",
                        "03_Cover_Vorderansicht_5x8.pdf", "04_KDP_Daten_und_Hinweise.txt"])
    verify(interior, cover, front)
    print("Fertig:", OUT)


if __name__ == "__main__":
    main()
