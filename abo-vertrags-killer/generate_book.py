import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGE_W = 360
PAGE_H = 576
TOTAL_PAGES = 120

INK = (0.0, 0.0, 0.0)
PAPER = (1.0, 0.985, 0.96)
WHITE = (1.0, 1.0, 1.0)
PINK = (1.0, 0.20, 0.55)
TURQUOISE = (0.05, 0.78, 0.76)
YELLOW = (1.0, 0.84, 0.25)
DARK_PINK = (0.22, 0.02, 0.12)
PALE_PINK = (1.0, 0.90, 0.95)
PALE_TURQUOISE = (0.88, 0.98, 0.98)
PALE_YELLOW = (1.0, 0.97, 0.82)
GREY = (0.40, 0.40, 0.40)
LIGHT_GREY = (0.86, 0.86, 0.86)

ACCENTS = {
    "pink": (PINK, PALE_PINK),
    "turquoise": (TURQUOISE, PALE_TURQUOISE),
    "yellow": (YELLOW, PALE_YELLOW),
    "mono": (INK, LIGHT_GREY),
}


def add(title, kicker="", body=None, lines=0, note="", fields=None, table=None, accent="pink", mascot=False, style="standard"):
    PAGES.append({
        "title": title,
        "kicker": kicker,
        "body": body or [],
        "lines": lines,
        "note": note,
        "fields": fields or [],
        "table": table,
        "accent": accent,
        "mascot": mascot,
        "style": style,
    })


PAGES = []

add("ZACK! WEG DAMIT!", "DER ABO- & VERTRAGS-KILLER", [
    "Weniger Abbuchen. Mehr Leben.",
    "Das Buch, das deine Abos killt.",
], fields=["Name", "Startdatum"], accent="pink", mascot=True, style="cover")

add("Kleingedrucktes, groß erklärt", "IMPRESSUM & HINWEISE", [
    "Herausgeber: [Name]",
    "Adresse: [Adresse]",
    "Kontakt: [E-Mail oder Website]",
    "Version 1.0 | 120 Seiten | Format 127 × 178 mm",
    "Dieses Buch gibt allgemeine Orientierung und ersetzt keine Rechts-, Steuer- oder Finanzberatung. Kündigungsfristen, Tarife und Anbieterbedingungen können sich ändern. Prüfe die aktuellen Informationen deines Vertrags.",
], accent="turquoise")

add("So funktioniert's", "DEIN STARTPAKET", [
    "- Nimm dir 20 Minuten und einen Stift.",
    "- Halte die letzten drei Kontoauszüge bereit.",
    "- Wähle ein Monatsziel, zum Beispiel 30 Euro gespart.",
    "- Arbeite die Seiten der Reihe nach oder springe direkt zum ersten Move.",
], note="Kein Perfektionsdruck. Ein ehrlicher Eintrag schlägt zehn schöne, aber falsche.", accent="yellow")

add("Welcher Abo-Typ bist du?", "REALITY-CHECK", [
    "1. Free Trial gesehen: sofort starten, vergleichen oder ignorieren?",
    "2. Dein Kontoauszug: aufgeräumt oder Abo-Dschungel?",
    "3. Neues Abo? Nur mit Plan oder spontan?",
    "4. Kündigen: sofort erledigt oder auf später verschoben?",
], fields=["Dein Abo-Typ", "Dein nächster Move"], accent="pink")

add("01 / DEIN ABO-RADAR", "BESTANDSAUFNAHME", [
    "Ziel dieser Seite: Du erkennst, was tatsächlich monatlich abbucht.",
    "Gehe die Kategorien ruhig durch. Auch kleine Beträge zählen.",
], note="Dein Abo-Check beginnt mit Sicht, nicht mit Scham.", accent="pink", mascot=True, style="section")

add("Dein Abo-Radar", "KATEGORIEN ABHAKEN", [
    "[ ] Video-Streaming",
    "[ ] Musik und Podcasts",
    "[ ] Gaming und In-Game-Käufe",
    "[ ] Apps, Cloud und Software",
    "[ ] Social Media und News",
    "[ ] Fitness, Dating und Lifestyle",
    "[ ] Shopping und Lieferdienste",
    "[ ] Handy und Internet",
    "[ ] Strom, Gas und Versicherungen",
    "[ ] Clubs und Sonstiges",
], note="Was nicht in der Liste steht, kommt auf die nächste Tracker-Seite.", accent="turquoise")

add("Was kostet dich das wirklich?", "DEIN GELD-CHECK", [
    "Wirklicher Monatspreis = Monatsbetrag + Jahresbetrag ÷ 12 + Extras.",
    "Beispiel: 8 Euro im Monat plus 96 Euro im Jahr ergeben 16 Euro monatlich.",
    "Notiere den Betrag so, wie er wirklich von deinem Konto abgeht.",
], fields=["Mein wirklicher Preis", "Rechnung"], accent="yellow")

add("Kontoauszug-Safari", "LETZTE DREI MONATE", [
    "- Markiere wiederkehrende Abbuchungen.",
    "- Suche nach geringen Beträgen, die du übersehen hast.",
    "- Prüfe auch Kartenzahlungen und PayPal.",
    "- Schreibe jeden Fund in den Abo-Tracker.",
], note="Ein Fund pro Auszug ist schon ein gutes Ergebnis.", accent="pink")

for start in (1, 4, 7, 10):
    end = start + 2
    add(f"Abo-Inventur {start}–{end}", "LAUFENDE VERTRÄGE", [
        "Anbieter, Betrag, Intervall, Verlängerungsdatum und Kündigungsfrist eintragen.",
    ], table={
        "headers": ["Anbieter", "Betrag", "Intervall", "Frist"],
        "rows": [[f"Nr. {n}", "", "", ""] for n in range(start, end + 1)],
        "widths": [0.34, 0.18, 0.20, 0.28],
    }, accent="turquoise" if start % 2 else "pink")

add("Genutzt oder nur dabei?", "NUTZUNGS-CHECK", [
    "Trage ein, wann du das Angebot zuletzt wirklich genutzt hast.",
], table={
    "headers": ["Angebot", "Zuletzt genutzt", "Entscheidung"],
    "rows": [["", "", ""] for _ in range(6)],
    "widths": [0.40, 0.30, 0.30],
}, note="Entscheidung: behalten, downgraden, pausieren oder kündigen.", accent="yellow")

add("Familien- und Mitnutzer-Check", "GEMEINSAMKEITEN KLÄREN", [
    "- Wer nutzt welches Konto?",
    "- Ist eine Familien- oder Team-Lizenz erlaubt und günstiger?",
    "- Wer erhält die Kündigungsbestätigung?",
    "- Welche Daten oder Käufe müssen vorher exportiert werden?",
], fields=["Konto oder Vertrag", "Betroffene Person", "Nächster Schritt"], accent="pink")

add("Jahresabofalle", "VERLÄNGERUNG IM BLICK", [
    "Ein günstiger Jahrespreis ist nur gut, wenn du das Angebot wirklich nutzt.",
    "Trage Bestellung, Verlängerung und letzte Kündigungsmöglichkeit ein.",
], fields=["Anbieter", "Bestelldatum", "Verlängerung", "Letzte Kündigungsmöglichkeit"], accent="turquoise")

add("Dein erster Move", "ERSTER SIEG", [
    "Wähle einen Vertrag, den du sofort kündigen kannst.",
    "Ein einfacher Vertrag raus, sofort mehr Kontrolle.",
], fields=["Anbieter", "Kündigungsfrist", "Geplanter Termin", "Gesparter Betrag"], note="Erster Sieg zuerst. Der Rest wird leichter.", accent="yellow", mascot=True)

add("02 / FRISTEN IM GRIFF", "KÜNDIGUNGS-KALENDER", [
    "Trage für jeden Vertrag die letzte Kündigungsmöglichkeit ein.",
    "Plane zwei Wochen Puffer ein, damit der Versand nicht zum Stressfaktor wird.",
], note="Ein Kalender ohne Erinnerung ist nur dekorativ.", accent="pink", mascot=True, style="section")

calendar_pairs = [
    ("Januar", "Februar"),
    ("März", "April"),
    ("Mai", "Juni"),
    ("Juli", "August"),
    ("September", "Oktober"),
    ("November", "Dezember"),
]
for index, (first, second) in enumerate(calendar_pairs):
    add(f"Fristenkalender {first} & {second}", "LETZTE KÜNDIGUNGSMÖGLICHKEIT", [
        "Trage pro Monat die Verträge ein, die hier enden oder verlängert werden.",
    ], table={
        "headers": [first, second],
        "rows": [["", ""] for _ in range(7)],
        "widths": [0.50, 0.50],
    }, accent="turquoise" if index % 2 == 0 else "pink")

add("Fristen-Falle", "DREI HÄUFIGE FALLEN", [
    "- Kündigungsfrist endet am letzten Tag der Vertragslaufzeit.",
    "- Der Zugang bei der Firma zählt, nicht nur das Absendedatum.",
    "- Automatisch verlängernde Verträge brauchen eine feste Erinnerung.",
], note="Im Zweifel früher kündigen und den Eingangsnachweis behalten.", accent="yellow")

add("Kündigungsdatum berechnen", "MIT PUFFER PLANEN", [
    "Vertragsende minus Kündigungsfrist minus zwei zusätzliche Tage Puffer = dein Versandtermin.",
    "Beispiel: Ende 31. Juli, eine Frist von einem Monat, zwei zusätzliche Tage Puffer: spätestens 28. Juni.",
], fields=["Vertragsende", "Kündigungsfrist", "Mein Versandtermin"], accent="pink")

add("Erinnerungssystem", "DREI ERINNERUNGEN", [
    "- Erste Erinnerung: vier Wochen vorher.",
    "- Zweite Erinnerung: zwei Wochen vorher.",
    "- Letzte Erinnerung: eine Woche vorher.",
], fields=["Anbieter", "Erinnerung 1", "Erinnerung 2", "Erinnerung 3"], accent="turquoise")

add("Vertragslaufzeit entziffern", "BEGRIFFE CHECKEN", [
    "- Laufzeit: Wie lange bindet dich der Vertrag?",
    "- Kündigungsfrist: Wann muss die Kündigung beim Anbieter ankommen?",
    "- Verlängerung: Um wie lange verlängert sich der Vertrag automatisch?",
    "- Sonderkündigungsrecht: Gibt es einen konkreten Auslöser?",
], note="Formulierungen im Vertrag haben Vorrang vor pauschalen Aussagen.", accent="pink")

add("Frist verpasst?", "PLAN B", [
    "- Vertrag bis zum regulären Ende nutzen und nächste Erinnerung setzen.",
    "- Anbieter um eine Kulanz oder ein Sonderkündigungsrecht bitten.",
    "- Alternativen vergleichen, bevor du etwas Neues abschließt.",
    "- Keine vorschnellen Doppelverträge.",
], fields=["Anbieter", "Neues Enddatum", "Nächste Erinnerung"], accent="turquoise")

add("03 / KÜNDIGEN OHNE DRAMA", "DEIN KÜNDIGUNGS-PLAN", [
    "Ziel: Klar, kurz, nachweisbar.",
    "Nutze eine Vorlage, passe sie an und versende über einen Kanal mit Nachweis.",
], note="Höflich bleibt optional. Eindeutig ist Pflicht.", accent="pink", mascot=True, style="section")

add("Der 3-Sätze-Plan", "KÜNDIGUNG AUF DEN PUNKT", [
    "1. Ich kündige den Vertrag [Anbieter und Kundennummer].",
    "2. Der Vertrag soll zum [Datum] enden.",
    "3. Bitte bestätige Kündigung und Enddatum schriftlich.",
], note="Mehr brauchst du für den Standardfall nicht.", accent="yellow")

add("E-Mail-Vorlage: Standard", "COPY, PASTE, SEND", [
    "Betreff: Kündigung meines Vertrags [Kundennummer]",
    "Sehr geehrtes Kundenservice-Team,",
    "hiermit kündige ich meinen Vertrag [Produkt] mit der Kundennummer [Nummer] ordentlich zum [Datum]. Bitte bestätigen Sie den Eingang und das Enddatum schriftlich.",
    "Mit freundlichen Grüßen [Name]",
], lines=2, accent="pink")

add("E-Mail-Vorlage: Jahresabo", "MIT FRISTBEZUG", [
    "Betreff: Ordentliche Kündigung zum [Datum]",
    "Sehr geehrtes Kundenservice-Team,",
    "hiermit kündige ich mein Jahresabo [Produkt], Kundennummer [Nummer], fristgerecht zum [Datum]. Der Vertrag endet nach meinem Verständnis am [Vertragsende]. Bitte bestätigen Sie Kündigung und Enddatum.",
    "Mit freundlichen Grüßen [Name]",
], lines=2, accent="turquoise")

add("E-Mail-Vorlage: Frist verpasst", "KULANZ ANFRAGEN", [
    "Betreff: Bitte um Sonderkündigung zum [Datum]",
    "Sehr geehrtes Kundenservice-Team,",
    "Mein Vertrag [Produkt] verlängert sich am [Datum]. Aufgrund [kurzer Grund] bitte ich um eine Sonderkündigung zum [Gewünschtes Datum]. Bitte teilen Sie mir mit, ob das möglich ist.",
    "Mit freundlichen Grüßen [Name]",
], note="Der kurze Grund bleibt sachlich.", accent="yellow")

add("Brief-Vorlage", "FORMELL & NACHWEISBAR", [
    "[Name] [Adresse] [Kundennummer]",
    "An [Anbieter] [Adresse]",
    "Ort, Datum",
    "Betreff: Kündigung meines Vertrags [Produkt]",
    "hiermit künde ich meinen Vertrag ordentlich zum [Datum]. Bitte bestätigen Sie Eingang und Enddatum schriftlich.",
    "[Unterschrift]",
], lines=2, accent="pink")

add("Kontaktdaten-Check", "RICHTIGEN KANAL FINDEN", [
    "Suche im Kundenkonto nach Kündigung, Kontakt oder Hilfebereich.",
    "Notiere Support-Adresse, Kundennummer und verfügbaren Kanal für den Nachweis.",
], fields=["Anbieter", "Support-Adresse", "Kundennummer", "Kanal für den Nachweis"], accent="turquoise")

add("Anruf-Skript", "KUNDENSERVICE", [
    "- Namen und Kundennummer bereithalten.",
    "- Kurz erklären: Ich kündige zum [Datum].",
    "- Nach Bestätigung und Enddatum fragen.",
    "- Notiere Namen, Datum und gegebene Auskunft.",
], note="Wichtig: eine telefonische Zusage ist nicht dasselbe wie eine schriftliche Bestätigung.", accent="yellow")

add("Chat-Skript", "KUNDENSERVICE", [
    "Hallo, ich möchte meinen Vertrag [Produkt] mit der Kundennummer [Nummer] zum [Datum] kündigen.",
    "Bitte senden Sie mir die Bestätigung und das Enddatum im Chat oder per E-Mail.",
    "Falls ein Binding-Angebot nötig ist: Ich entscheide nach Preis und Nutzen, nicht unter Druck.",
], accent="pink")

add("Binding-Angebot?", "DEIN FILTER", [
    "- Nutze ich das Angebot in den nächsten drei Monaten?",
    "- Ist der neue Preis wirklich besser als ein Wechsel?",
    "- Bleibt die Kündigungsmöglichkeit klar dokumentiert?",
    "- Will ich das überhaupt, oder nur kurz nicht kündigen?",
], fields=["Angebot", "Mein Beschluss"], accent="turquoise")

add("Zugang sichern", "VOR DER KÜNDIGUNG", [
    "- Rechnungen und Verträge herunterladen.",
    "- Zwei-Faktor-Zugänge und Kontakte zur Kontowiederherstellung prüfen.",
    "- Kein wichtiges Konto mit dem Vertrag löschen.",
], fields=["Unterlagen gesichert", "Zugang geprüft"], accent="yellow")

add("Datenexport & Erinnerungen", "NICHTS WICHTIGES VERLIEREN", [
    "Exportiere Playlists, Fotos, Dokumente oder Trainingsdaten, falls verfügbar.",
    "Prüfe, wie lange Daten nach der Kündigung verfügbar bleiben.",
], lines=4, accent="pink")

add("Restguthaben & Hardware", "ABRECHNUNGS-CHECK", [
    "[ ] Guthaben oder Gutschriften prüfen",
    "[ ] Leasing von Geräten und Rückgabe klären",
    "[ ] Zahlwege und Einzüge entfernen",
    "[ ] Offene Rechnungen begleichen",
], fields=["Offener Punkt", "Klärung bis"], accent="turquoise")

add("Bestätigung aufbewahren", "NACHWEIS-ORDNER", [
    "Speichere E-Mail, PDF, Brief und Screenshot an einem festen Ort.",
    "Benenne Dateien einheitlich: Anbieter_JJJJ-MM-TT_Kündigung.",
], table={
    "headers": ["Anbieter", "Datum", "Ablageort"],
    "rows": [["", "", ""] for _ in range(4)],
    "widths": [0.40, 0.25, 0.35],
}, accent="yellow")

for start in (1, 5):
    end = start + 3
    add(f"Kündigungs-Tracker {start}–{end}", "STATUS DOKUMENTIEREN", [
        "Status: vorbereitet, versendet, bestätigt, beendet oder offen.",
    ], table={
        "headers": ["Anbieter", "Versand", "Bestätigt", "Status"],
        "rows": [[f"Nr. {n}", "", "", ""] for n in range(start, end + 1)],
        "widths": [0.34, 0.22, 0.22, 0.22],
    }, accent="pink" if start == 1 else "turquoise")

add("04 / SPAREN OHNE SPARMODUS", "DEIN GELD-DEAL", [
    "Sparen soll sich nicht wie Verzicht anfühlen, sondern wie Kontrolle.",
    "Lege ein konkretes Ziel fest und überweise den Effekt sofort.",
], note="Der beste Spartipp ist einer, den du beibehaltst.", accent="pink", mascot=True, style="section")

add("Dein Sparziel", "MONATSZIEL", [
    "Wähle einen Betrag, der zu deinem Leben passt.",
    "Formel: bisherige Abo-Kosten minus neue Abo-Kosten = monatlicher Effekt.",
], fields=["Monatsziel", "Sparkonto oder Topf", "Übertragung am"], accent="yellow")

add("Deine Abo-Jahresrechnung", "JAHRESKOSTEN SICHTBAR", [
    "Addiere alle monatlichen und jährlichen Zahlungen.",
    "Multipliziere Monatsbeträge mit zwölf und addiere Jahresbeträge.",
], fields=["Monatsbeträge summiert", "Jahresbeträge summiert", "Gesamte Jahreskosten"], accent="pink")

add("Kosten pro Nutzung", "WERT STATT PREIS", [
    "Kosten pro Nutzung = wirklicher Preis ÷ tatsächliche Nutzungen im Zeitraum.",
    "Beispiel: 12 Euro und zwei Nutzungen bedeuten sechs Euro pro Nutzung.",
], table={
    "headers": ["Angebot", "Kosten", "Nutzungen", "Pro Nutzung"],
    "rows": [["", "", "", ""] for _ in range(4)],
    "widths": [0.34, 0.20, 0.22, 0.24],
}, accent="turquoise")

add("Teilen ohne Ärger", "FAMILY PLAN CHECK", [
    "- Ist Mehrnutzerfreigabe ausdrücklich erlaubt?",
    "- Sind die Gesamtkosten nach Aufteilung wirklich niedriger?",
    "- Sind Daten, Käufe und Zugänge klar geregelt?",
], note="Teilen nur mit klaren Regeln und erlaubten Tarifen.", accent="yellow")

add("Jahresabo vs Monat", "VERGLEICH RECHNEN", [
    "Vergleiche den Jahrespreis mit dem Preis für zwölf Monate und mit deiner tatsächlichen Nutzung.",
    "Ein niedriger Grundpreis ist nicht automatisch das bessere Angebot.",
], fields=["Kosten für zwölf Monate", "Jahrespreis", "Meine Nutzung", "Beschluss"], accent="pink")

add("Pause statt Kill?", "OPTIONEN PRÜFEN", [
    "- Pausierung möglich?",
    "- Kosten während der Pause?",
    "- Daten bleiben erhalten?",
    "- Automatische Verlängerung während der Pause?",
], fields=["Angebot", "Pause möglich", "Kosten", "Erinnerung"], accent="turquoise")

add("Günstiger statt raus", "KLEINER TARIF", [
    "Prüfe, ob ein günstigerer Tarif deine benötigten Features abdeckt.",
    "Vergleiche Preis, Limits und Kündigungsbedingungen.",
], fields=["Aktueller Tarif", "Günstigerer Tarif", "Ersparnis"], accent="yellow")

add("Add-on-Audit", "EXTRAS AUSBAUEN", [
    "[ ] Cloud-Speicher",
    "[ ] Versicherungen im Shop",
    "[ ] Premium Support",
    "[ ] Zusätzliche Lizenzen oder Geräte",
    "[ ] Optionen zur automatischen Verlängerung",
], note="Jedes Add-on braucht einen Grund, der dich überzeugt.", accent="pink")

add("Rabattfalle", "NUR WEIL BILLIG?", [
    "- Brauche ich das Produkt auch ohne Rabatt?",
    "- Wie hoch ist der Preis nach der Aktion?",
    "- Binde ich mich für ein Jahr?",
    "- Kann ich später leicht wechseln?",
], accent="turquoise")

add("Probeabofalle", "TRIAL IM KALENDER", [
    "Trage Start, Ende und Erinnerung zur Kündigung eines Probeabos ein.",
    "Entscheide vor Ablauf, nicht nach der ersten Abbuchung.",
], fields=["Anbieter", "Start", "Ende", "Erinnerung zur Kündigung"], accent="yellow")

add("Rabatte & Sondertarife", "PASSEND PRÜFEN", [
    "[ ] Rabatt für Studierende",
    "[ ] Tarif für Familien",
    "[ ] Öffentliche Förderung",
    "[ ] Tarif für Unternehmen",
    "[ ] Rabatt bei jährlicher Zahlung",
], note="Nutze nur Tarife, die zu deiner Situation passen.", accent="pink")

add("Bank & Gebühren-Check", "VERSTECKTE KOSTEN", [
    "[ ] Kontopflege und Kartenzahlungen prüfen",
    "[ ] Auslandseinsatz und Währungsumrechnung prüfen",
    "[ ] Wiederkehrende Gebühren von Drittanbietern finden",
], fields=["Gebühr", "Anbieter", "Aktion"], accent="turquoise")

add("Impuls-Käufe", "DIE 24-STUNDEN-REGEL", [
    "Lege neue Abos für 24 Stunden auf Eis.",
    "Schreibe auf, welches Problem du damit lösen willst.",
    "Vergleiche den Preis mit einem bestehenden Angebot.",
], fields=["Mein Impuls", "Mein späterer Beschluss"], accent="yellow")

add("Kauf-Stopp-Wochenende", "WOCHENEND-CHALLENGE", [
    "Ein Wochenende ohne neue Abos und Impulskäufe.",
    "Nutze bestehende Angebote statt etwas Neues zu kaufen.",
    "Notiere den gesparten Betrag am Sonntag.",
], fields=["Gespart", "Was ich stattdessen getan habe"], accent="pink")

add("Sparerfolg", "SOFORT ÜBERWEISEN", [
    "Überweise den gesparten Betrag direkt nach der Kündigung oder dem Wechsel.",
    "Ein fixer Topf macht den Effekt sichtbar.",
], fields=["Betrag", "Topf", "Datum"], note="Beobachteter Effekt motiviert den nächsten Zack.", accent="turquoise", mascot=True)

add("05 / TARIFE & MITGLIEDSCHAFTEN", "STROM, GAS, HANDY & MEHR", [
    "Wechsel nicht nur nach Werbung, sondern nach Verbrauch und Gesamtkosten.",
    "Nutze diese Seiten als dein Tarif-Wechsel-Plan.",
], accent="pink", mascot=True, style="section")

add("Dein Verbrauch notieren", "DATEN VOR VERGLEICH", [
    "Ohne Verbrauchsdaten ist jeder Tarifvergleich eine Schätzung.",
], fields=["Strom kWh pro Jahr", "Gas kWh pro Jahr", "Mobile Daten pro Monat", "Internetgeschwindigkeit"], accent="yellow")

add("Stromtarif-Check", "GRUNDSTROM & ARBEITSPREIS", [
    "[ ] Grundpreis und Arbeitspreis vergleichen",
    "[ ] Vertragslaufzeit prüfen",
    "[ ] Preisgarantie und Preisanpassungsklauseln lesen",
    "[ ] Zahlungsweise und Bonusbedingungen prüfen",
], note="Der billigste Tarif ist nicht automatisch der passendste.", accent="pink")

add("Stromtarif-Protokoll", "AKTUELL GEGEN NEU", [
    "Notiere die wichtigsten Werte und den Effekt pro Jahr.",
], table={
    "headers": ["Position", "Aktuell", "Neu", "Differenz"],
    "rows": [["", "", "", ""] for _ in range(5)],
    "widths": [0.34, 0.22, 0.22, 0.22],
}, accent="turquoise")

add("Gastarif-Check", "VERBRAUCH & LAUFZEIT", [
    "[ ] Verbrauch und Anschlusswerte vergleichen",
    "[ ] Grundpreis und Arbeitspreis prüfen",
    "[ ] Vertragsdauer und Kündigungsfrist notieren",
    "[ ] Wechseltermin und Versorgung sicher planen",
], accent="yellow")

add("Heizen & Verbrauch", "VERBRAUCH VOR TARIF", [
    "- Heizung und Lüftungsverhalten prüfen.",
    "- Stand-by-Verbraucher reduzieren.",
    "- Vergleichswerte nur mit ähnlichem Verbrauch nutzen.",
], lines=3, accent="pink")

add("Handy-Abo entwirren", "DATEN, GESCHWINDIGKEIT & GERÄT", [
    "- Reicht dein Datenvolumen wirklich?",
    "- Gilt nach Verbrauch eine Drosselung?",
    "- Ist ein neues Gerät finanziert oder geleast?",
    "- Wie lang sind Laufzeit und Kündigungsfrist?",
], accent="turquoise")

add("Handy-Wechsel-Checkliste", "OHNE LÜCKEN WECHSELN", [
    "[ ] Neuen Tarif vor altem Vertragsende starten",
    "[ ] Rufnummernmitnahme klären",
    "[ ] Gerät und Finanzierung getrennt prüfen",
    "[ ] Alte SIM und Verträge sauber beenden",
], fields=["Alter Anbieter", "Neuer Anbieter", "Wechseltermin"], accent="yellow")

add("Dein neuer Handy-Tarif", "VERGLEICHSMATRIX", [
    "Trage die Angebote ein, die zu deinem Verbrauch passen.",
], table={
    "headers": ["Anbieter", "Daten", "Gesamtpreis", "Laufzeit"],
    "rows": [["", "", "", ""] for _ in range(4)],
    "widths": [0.30, 0.20, 0.25, 0.25],
}, accent="pink")

add("Internet & TV-Check", "DOPPELTE LEISTUNGEN", [
    "[ ] Geschwindigkeit und Datenlimits prüfen",
    "[ ] TV-Pakete und Senderpakete vergleichen",
    "[ ] Installationskosten einrechnen",
    "[ ] Kündigungsfrist und Umzugsklausel prüfen",
], accent="turquoise")

add("Internet-Wechsel: Umzug", "TERMINPLAN", [
    "Prüfe Verfügbarkeit an der neuen Adresse vor dem Vertrag.",
    "Plane den alten und den neuen Anschluss ohne teure Überschneidung.",
], fields=["Neue Adresse", "Verfügbarkeit", "Alter Vertrag bis", "Neuer Start"], accent="yellow")

add("Router & Hardware-Leasing", "GERÄTEKOSTEN", [
    "Prüfe Kauf, Leasing, Rückgabe und Rücksendekosten.",
], fields=["Gerät", "Monatliche Gebühr", "Rückgabe bis", "Rücksendekosten"], accent="pink")

add("Versicherungen: Doppelt?", "DECKUNG PRÜFEN", [
    "[ ] Gleiche Risiken mehrfach versichert?",
    "[ ] Pflicht oder freiwillig?",
    "[ ] Selbstbeteiligung und Leistungen vergleichen",
    "[ ] Bestehende Deckungen über andere Verträge prüfen",
], note="Keine Kündigung ohne Prüfung der neuen Absicherung.", accent="turquoise")

add("Versicherungs-Lücken-Check", "VOR DEM WECHSEL", [
    "- Welche Schäden oder Personen sind abgedeckt?",
    "- Gibt es Wartezeiten oder Ausschlüsse?",
    "- Passt die Versicherung zu deinem aktuellen Leben?",
], fields=["Offene Frage", "Antwort oder Fachkontakt"], accent="yellow")

add("Gaming, Clubs & Mitgliedschaften", "WEITERE LAUFENDE ZAHLUNGEN", [
    "Erfasse auch Zahlungen, die nicht klassisch als Abo gelten.",
], table={
    "headers": ["Anbieter", "Betrag", "Intervall", "Aktion"],
    "rows": [["", "", "", ""] for _ in range(5)],
    "widths": [0.34, 0.18, 0.20, 0.28],
}, accent="pink")

add("Domains, Parking & Co.", "DER LANGE SCHWANZ", [
    "Prüfe Speicher, Software, Domains, Parkgebühren und Mitgliedsbeiträge.",
], table={
    "headers": ["Zahlung", "Betrag", "Intervall", "Aktion"],
    "rows": [["", "", "", ""] for _ in range(5)],
    "widths": [0.34, 0.18, 0.20, 0.28],
}, accent="turquoise")

add("06 / 30 TAGE WENIGER ABO-STRESS", "DEIN 30-TAGE-DEAL", [
    "Woche 1: Sicht schaffen und ersten Move machen.",
    "Woche 2: Kündigen, dokumentieren und sparen.",
    "Woche 3: Tarife und Verträge optimieren.",
    "Woche 4: Kontrollieren und System etablieren.",
], note="Pro Tag reichen 15 bis 30 Minuten.", accent="pink", mascot=True, style="section")

challenge_pages = [
    (1, "Start & Ziel", "Nimm dir das Buch, wähle dein Sparziel und lege deinen Stift bereit.", "Mein Ziel"),
    (2, "Kontoauszug-Safari", "Gehe die letzten drei Kontoauszüge durch und markiere wiederkehrende Zahlungen.", "Neue Funde"),
    (3, "Abo-Inventur Teil 1", "Trage die ersten neun Verträge mit Betrag, Intervall und Frist ein.", "Erfasste Verträge"),
    (4, "Abo-Inventur Teil 2", "Ergänze die restlichen Verträge und prüfe doppelte oder kleine Beträge.", "Erfasste Verträge"),
    (5, "Fristen und Erinnerungen", "Trage alle Kündigungsfristen in deinen Kalender und setze erste Erinnerungen.", "Eingetragene Fristen"),
    (6, "Erster Move", "Kündige einen einfachen Vertrag und speichere den Versandnachweis.", "Gesparter Betrag"),
    (7, "Wochen-Check", "Prüfe offene Punkte, überweise gespartes Geld und plane die nächste Aktion.", "Wocheneffekt"),
    (8, "Vorlagen fertigmachen", "Passe E-Mail oder Briefvorlage an und sammle Kontaktdaten.", "Vorbereitete Verträge"),
    (9, "Kündigungen Teil 1", "Versende die nächsten zwei Kündigungen und sichere die Bestätigungen.", "Versendete Kündigungen"),
    (10, "Kündigungen Teil 2", "Schließe die restlichen geplanten Kündigungen ab.", "Bestätigte Kündigungen"),
    (11, "Binding-Angebot checken", "Entscheide sachlich über Angebote und dokumentiere deinen Beschluss.", "Entscheidungen"),
    (12, "Nachweise & Zugang", "Sichere Bestätigungen, Datenexporte und wichtige Zugänge.", "Offene Dokumente"),
    (13, "Spar-Überweisung", "Überweise die gesparten Beträge auf dein Sparkonto.", "Überwiesener Betrag"),
    (14, "Halbzeit-Check", "Vergleiche Ist-Zustand und Ziel. Wähle die drei wichtigsten Restpunkte.", "Drei Restpunkte"),
    (15, "Stromtarif-Check", "Vergleiche Grundpreis, Arbeitspreis und Laufzeit mit deinem Verbrauch.", "Nächster Tarifschritt"),
    (16, "Handy-Check", "Prüfe Datenvolumen, Drosselung, Gerät und Kündigungsfrist.", "Handy-Entscheidung"),
    (17, "Internet & TV", "Vergleiche Geschwindigkeit, Pakete, Installation und Umzugskonditionen.", "Internet-Entscheidung"),
    (18, "Versicherungen & Clubs", "Prüfe doppelte Deckungen, Lücken und nicht klassische Mitgliedschaften.", "Offene Prüfungen"),
    (19, "Verbleibendes optimieren", "Wechsle zu einem günstigeren Tarif, pausiere oder kündige die weniger genutzten Angebote.", "Optimierte Verträge"),
    (20, "Jahresverträge", "Prüfe Verlängerungstermine und entscheide vor der automatischen Verlängerung.", "Jahresentscheidungen"),
    (21, "Erinnerungssystem", "Richte für alle verbleibenden Verträge drei Erinnerungen ein.", "Aktive Erinnerungen"),
    (22, "Wechsel oder verhandeln", "Starte passende Tarifwechsel oder bitte um bessere Konditionen für Bestandskunden.", "Gestartete Wechsel"),
    (23, "Rest kündigen", "Beende die letzten beschlossenen Verträge und sichere den Nachweis.", "Beendete Verträge"),
    (24, "Dokumente ordnen", "Lege einen Ordner für Verträge, Kündigungen und Bestätigungen an.", "Vollständiger Ordner"),
    (25, "Effekt berechnen", "Vergleiche deine Abo-Kosten vorher und nachher und berechne den Jahreseffekt.", "Monatseffekt"),
    (26, "Nächsten Check setzen", "Lege den nächsten monatlichen Check in deinen Kalender.", "Nächster Check"),
    (27, "Family & Friends", "Teile nützliche Vorlagen mit Personen, die denselben Check brauchen.", "Geteilte Ressourcen"),
    (28, "Ein Tag ohne neues Abo", "Verzichte an einem Tag auf neue Abos und nutze bestehende Angebote.", "Vermiedene Käufe"),
    (29, "Finale Kontrolle", "Prüfe Tracker, Kontobewegungen, Bestätigungen und offene Fristen.", "Offene Punkte"),
    (30, "Feier & nächster Check", "Feiere den Effekt, überweise das Geld und starte das monatliche System.", "Nächstes Ziel"),
]
for number, title, task, field in challenge_pages:
    add(f"Tag {number}: {title}", f"30-TAGE-CHECK / TAG {number:02d}", [task], fields=[field, "Erledigt am"], accent="turquoise" if number % 2 == 0 else "pink")

add("07 / DEIN CHECK FÜR DANACH", "MONATLICHER ABO-CHECK", [
    "Einmal etabliert, braucht dein System nur noch einen kurzen monatlichen Check.",
    "Neue Verträge kommen sofort in denselben Tracker.",
], note="Kontrolle ist leichter als Dauerdisziplin.", accent="pink", mascot=True, style="section")

add("Deine Abo-Liste", "DEIN ZENTRALER TRACKER", [
    "Nutze diese Liste für den monatlichen Check.",
], table={
    "headers": ["Anbieter", "Betrag", "Frist", "Status"],
    "rows": [["", "", "", ""] for _ in range(8)],
    "widths": [0.34, 0.18, 0.22, 0.26],
}, accent="yellow")

add("Kosten vorher & nachher", "DEIN WIRKUNGSNACHWEIS", [
    "Trage die Summen aus deiner Abo-Jahresrechnung ein.",
], fields=["Abo-Kosten vorher monatlich", "Abo-Kosten nachher monatlich", "Monatseffekt", "Jahreseffekt"], accent="pink")

add("Kündigungsbelege", "ALLES AN EINEM ORT", [
    "[ ] Bestätigung der Kündigung",
    "[ ] Nachweis des Eingangs",
    "[ ] Enddatum dokumentiert",
    "[ ] Datenexport gesichert",
    "[ ] Hardware-Rückgabe geklärt",
], table={
    "headers": ["Anbieter", "Beleg vorhanden", "Ablageort"],
    "rows": [["", "", ""] for _ in range(3)],
    "widths": [0.34, 0.28, 0.38],
}, accent="turquoise")

add("Wichtige Kontakte & Links", "SCHNELL ZUR HAND", [
    "Speichere die wichtigsten Kontakte und Links direkt im Buch.",
], fields=["Anbieter", "Support", "Kundenservice", "Link zur Kündigung"] * 2, accent="yellow")

add("Notizen: Kundenkontakt", "PROTOKOLL", [
    "Datum, Kontaktweg, Namen und Vereinbarungen notieren.",
], lines=8, accent="pink")

add("Notizen: Fristen", "KEIN TERMIN VERPASSEN", [
    "Nutze diese Seite für zusätzliche Fristen und Erinnerungen.",
], lines=8, accent="turquoise")

add("Ideen für später", "PARKPLATZ", [
    "Notiere Ideen, Vergleiche und nächste Projekte.",
], lines=8, accent="yellow")

add("Monatsbudget für Abos", "DEIN RAHMEN", [
    "Lege fest, wie viel du bewusst für digitale und vertragliche Leistungen ausgeben willst.",
], fields=["Budget pro Monat", "Aktuelle Abo-Kosten", "Verbleibender Betrag", "Nächstes Ziel"], accent="pink")

add("Monatlicher Check-in", "15 MINUTEN", [
    "- Neue Abbuchungen kontrollieren.",
    "- Fristen und Erinnerungen prüfen.",
    "- Offene Bestätigungen sammeln.",
    "- Sparziel und Sparkonto kontrollieren.",
], fields=["Datum", "Offene Punkte", "Nächste Aktion"], note="Ein kurzer Check pro Monat hält das System stabil.", accent="turquoise")

add("15-Minuten-Monats-Check", "DEIN MINI-CHECK", [
    "[ ] Minute 0–3: Tracker aktualisieren",
    "[ ] Minute 3–6: Kontoauszug prüfen",
    "[ ] Minute 6–9: Fristen kontrollieren",
    "[ ] Minute 9–12: Belege und offene Punkte",
    "[ ] Minute 12–15: Sparziel und nächsten Schritt",
], accent="yellow")

add("Mein Manifest", "MEIN GELD. MEINE REGELN.", [
    "Ich lasse nicht zu, dass Verträge unbemerkt mit mir gehen.",
    "Ich prüfe, kündige, vergleiche und dokumentiere.",
    "Ich gebe gespartes Geld einem Ziel, nicht einem weiteren Abo.",
    "Ich bleibe neugierig, aber nicht impulsiv.",
], fields=["Mein Satz für die Wand", "Datum"], accent="pink", mascot=True)

add("Dein nächstes Abo hat keine Chance.", "ZACK! WEG DAMIT!", [
    "Bestand aufgenommen. Fristen im Griff. Verträge gekündigt. Tarife optimiert.",
    "Dein monatlicher Check startet bei Seite 117.",
], fields=["Nächster Check", "Mein Sparziel"], note="Kleiner Zack. Klarer Effekt. Nächstes Mal gleich noch einmal.", accent="turquoise", mascot=True, style="final")

assert len(PAGES) == TOTAL_PAGES, len(PAGES)


def esc_pdf(text):
    raw = str(text).encode("cp1252", "replace")
    out = []
    for value in raw:
        if value in (40, 41, 92):
            out.append("\\" + chr(value))
        elif 32 <= value <= 126:
            out.append(chr(value))
        else:
            out.append(f"\\{value:03o}")
    return "".join(out)


def color_cmd(color, stroke=False):
    operator = "RG" if stroke else "rg"
    return f"{color[0]:.3f} {color[1]:.3f} {color[2]:.3f} {operator}\n"


def rect(x, y, w, h, color):
    return color_cmd(color) + f"{x:.2f} {y:.2f} {w:.2f} {h:.2f} re f\n"


def line(x1, y1, x2, y2, color=INK, width=0.7):
    return color_cmd(color, True) + f"{width:.2f} w {x1:.2f} {y1:.2f} m {x2:.2f} {y2:.2f} l S\n"


def polygon(points, color):
    commands = color_cmd(color)
    commands += f"{points[0][0]:.2f} {points[0][1]:.2f} m\n"
    for x, y in points[1:]:
        commands += f"{x:.2f} {y:.2f} l\n"
    return commands + "h f\n"


def circle(x, y, r, color):
    k = 0.552284 * r
    commands = color_cmd(color)
    commands += f"{x + r:.2f} {y:.2f} m\n"
    curves = [
        (x + r, y + k, x + k, y + r, x, y + r),
        (x - k, y + r, x - r, y + k, x - r, y),
        (x - r, y - k, x - k, y - r, x, y - r),
        (x + k, y - r, x + r, y - k, x + r, y),
    ]
    for c1x, c1y, c2x, c2y, x3, y3 in curves:
        commands += f"{c1x:.2f} {c1y:.2f} {c2x:.2f} {c2y:.2f} {x3:.2f} {y3:.2f} c\n"
    return commands + "f\n"


def text_width(text, size, bold=False):
    width = 0.0
    for char in str(text):
        if char in "iljI.,;:'!| ":
            width += 0.28
        elif char in "mwMW@":
            width += 0.82
        elif char.isupper():
            width += 0.62
        else:
            width += 0.52
    return width * size * (1.03 if bold else 1.0)


def wrap_text(text, size, max_width, bold=False):
    words = str(text).split()
    if not words:
        return [""]
    rows = []
    current = words[0]
    for word in words[1:]:
        candidate = current + " " + word
        if text_width(candidate, size, bold) <= max_width:
            current = candidate
        else:
            rows.append(current)
            current = word
    rows.append(current)
    return rows


def draw_text(commands, x, y, value, size=10, font="F1", color=INK):
    commands.append(color_cmd(color))
    commands.append(f"BT /{font} {size:.2f} Tf 1 0 0 1 {x:.2f} {y:.2f} Tm ({esc_pdf(value)}) Tj ET\n")


def draw_wrapped(commands, x, y, value, size, max_width, leading, font="F1", color=INK, bullet=False, accent=PINK):
    prefix = "- " if bullet else ""
    clean = str(value)[2:] if bullet else str(value)
    rows = wrap_text(clean, size, max_width - (12 if bullet else 0), font == "F2")
    if bullet:
        commands.append(rect(x, y + 3, 4, 4, accent))
    for row in rows:
        draw_text(commands, x + (12 if bullet else 0), y, row, size, font, color)
        y -= leading
    return y


def draw_mascot(commands, x, y, scale=1.0):
    r = 22 * scale
    card_color = LIGHT_GREY
    polygon([(x - 16 * scale, y + 15 * scale), (x - 20 * scale, y + 34 * scale), (x - 5 * scale, y + 21 * scale)], INK)
    polygon([(x + 16 * scale, y + 15 * scale), (x + 20 * scale, y + 34 * scale), (x + 5 * scale, y + 21 * scale)], INK)
    commands.append(circle(x, y, r, INK))
    commands.append(circle(x - 8 * scale, y + 6 * scale, 5 * scale, WHITE))
    commands.append(circle(x + 8 * scale, y + 6 * scale, 5 * scale, WHITE))
    commands.append(circle(x - 7 * scale, y + 6 * scale, 2 * scale, INK))
    commands.append(circle(x + 9 * scale, y + 6 * scale, 2 * scale, INK))
    commands.append(rect(x - 11 * scale, y - 11 * scale, 22 * scale, 8 * scale, WHITE))
    commands.append(rect(x - 15 * scale, y - 9 * scale, 30 * scale, 5 * scale, card_color))
    commands.append(line(x - 8 * scale, y - 7 * scale, x + 8 * scale, y - 7 * scale, INK, 1.2 * scale))
    commands.append(line(x - 20 * scale, y - 2 * scale, x - 30 * scale, y - 12 * scale, INK, 3 * scale))
    commands.append(line(x + 20 * scale, y - 2 * scale, x + 30 * scale, y - 12 * scale, INK, 3 * scale))
    commands.append(line(x - 10 * scale, y - 20 * scale, x - 13 * scale, y - 29 * scale, INK, 3 * scale))
    commands.append(line(x + 10 * scale, y - 20 * scale, x + 13 * scale, y - 29 * scale, INK, 3 * scale))


def note_height(note, accent):
    rows = wrap_text(note, 8.5, 264)
    return max(34, len(rows) * 11 + 16), rows


def draw_note(commands, note, accent_name):
    accent, pale = ACCENTS[accent_name]
    height, rows = note_height(note, accent_name)
    bottom = 44
    commands.append(rect(28, bottom, 304, height, pale))
    commands.append(rect(28, bottom, 5, height, accent))
    y = bottom + height - 15
    for row in rows:
        draw_text(commands, 42, y, row, 8.5, "F1", INK)
        y -= 11
    return bottom + height + 10


def draw_table(commands, table, y, accent):
    headers = table["headers"]
    rows = table["rows"]
    widths = table.get("widths") or [1 / len(headers)] * len(headers)
    total_width = 304
    heights = 22 + 24 * len(rows)
    x0 = 28
    commands.append(rect(x0, y - heights, total_width, heights, WHITE))
    commands.append(rect(x0, y - 22, total_width, 22, INK))
    x = x0
    for index, header in enumerate(headers):
        width = total_width * widths[index]
        draw_text(commands, x + 5, y - 15, header, 7.5, "F2", WHITE)
        x += width
    for row_index, row in enumerate(rows):
        row_y = y - 22 - row_index * 24
        if row_index % 2 == 0:
            commands.append(rect(x0, row_y - 24, total_width, 24, (0.94, 0.94, 0.94)))
        x = x0
        for col_index in range(len(headers)):
            width = total_width * widths[col_index]
            value = row[col_index] if col_index < len(row) else ""
            if value:
                draw_text(commands, x + 5, row_y - 15, str(value)[:28], 7.2, "F1", INK)
            x += width
    x = x0
    for width_ratio in widths[:-1]:
        x += total_width * width_ratio
        commands.append(line(x, y - heights, x, y, LIGHT_GREY, 0.5))
    for index in range(len(rows) + 1):
        grid_y = y - 22 - index * 24
        commands.append(line(x0, grid_y, x0 + total_width, grid_y, LIGHT_GREY, 0.5))
    commands.append(line(x0, y, x0 + total_width, y, INK, 0.7))
    commands.append(line(x0, y - heights, x0 + total_width, y - heights, INK, 0.7))
    commands.append(line(x0, y - heights, x0, y, INK, 0.7))
    commands.append(line(x0 + total_width, y - heights, x0 + total_width, y, INK, 0.7))
    return y - heights - 14


def standard_page(page, number):
    commands = [rect(0, 0, PAGE_W, PAGE_H, WHITE)]
    accent, pale = ACCENTS["mono"]
    commands.append(rect(0, PAGE_H - 8, PAGE_W, 8, INK))
    y = 532
    if page["kicker"]:
        draw_text(commands, 28, y, page["kicker"].upper(), 7.5, "F2", INK)
        y -= 28
    title_size = 22 if len(page["title"]) < 34 else 19
    title_rows = wrap_text(page["title"], title_size, 304, True)
    for row in title_rows:
        draw_text(commands, 28, y, row, title_size, "F2", INK)
        y -= title_size + 4
    y -= 8
    content_bottom = 44
    if page["note"]:
        content_bottom = draw_note(commands, page["note"], "mono")
    for block in page["body"]:
        bullet = block.startswith("- ")
        y = draw_wrapped(commands, 28, y, block, 9.5, 304, 13, "F1", INK, bullet, INK)
        y -= 4
    if page["table"]:
        y = draw_table(commands, page["table"], y, INK)
    for field in page["fields"]:
        if y < content_bottom + 34:
            raise ValueError(f"Layout overflow on page {number}: {page['title']}")
        draw_text(commands, 28, y, field, 8, "F2", GREY)
        commands.append(line(28, y - 12, 332, y - 12, LIGHT_GREY, 0.8))
        y -= 34
    for _ in range(page["lines"]):
        if y < content_bottom + 20:
            raise ValueError(f"Layout overflow on page {number}: {page['title']}")
        commands.append(line(28, y - 8, 332, y - 8, LIGHT_GREY, 0.8))
        y -= 23
    if y < content_bottom:
        raise ValueError(f"Layout overflow on page {number}: {page['title']}")
    if page["mascot"]:
        draw_mascot(commands, 306, 510, 0.55)
    commands.append(line(28, 32, 332, 32, LIGHT_GREY, 0.6))
    draw_text(commands, 28, 20, "ZACK! WEG DAMIT!", 7, "F2", INK)
    draw_text(commands, 292, 20, f"{number:03d} / {TOTAL_PAGES}", 7, "F1", GREY)
    return "".join(commands)


def draw_centered_text(commands, y, value, size, font, color, center=PAGE_W / 2):
    width = text_width(value, size, font == "F2")
    draw_text(commands, center - width / 2, y, value, size, font, color)


def outlined_rect(commands, x, y, w, h, fill, width=3):
    commands.append(color_cmd(fill))
    commands.append(color_cmd(INK, True))
    commands.append(f"{width:.2f} w {x:.2f} {y:.2f} {w:.2f} {h:.2f} re B\n")


def starburst(commands, cx, cy, outer, inner, points, fill):
    commands.append(color_cmd(fill))
    commands.append(color_cmd(INK, True))
    commands.append("4.00 w")
    for index in range(points * 2):
        angle = math.pi * index / points - math.pi / 2
        radius = outer if index % 2 == 0 else inner
        x = cx + math.cos(angle) * radius
        y = cy + math.sin(angle) * radius
        commands.append(f"{x:.2f} {y:.2f} {'m' if index == 0 else 'l'}\n")
    commands.append("h B\n")


def pop_art_monster(commands):
    outlined_rect(commands, 110, 100, 140, 62, WHITE)
    draw_text(commands, 132, 126, "ABO", 22, "F2", INK)
    commands.append(line(132, 144, 228, 144, INK, 2))
    commands.append(line(132, 154, 210, 154, INK, 2))
    polygon([(150, 220), (140, 255), (165, 230)], INK)
    polygon([(210, 220), (220, 255), (195, 230)], INK)
    commands.append(circle(180, 190, 45, INK))
    commands.append(circle(162, 202, 11, WHITE))
    commands.append(circle(198, 202, 11, WHITE))
    commands.append(circle(164, 202, 4, INK))
    commands.append(circle(200, 202, 4, INK))
    commands.append(color_cmd(WHITE))
    commands.append(color_cmd(INK, True))
    commands.append("3.00 w 140.00 160.00 m 220.00 160.00 l 205.00 138.00 l 155.00 138.00 l h B\n")
    polygon([(155, 160), (165, 160), (160, 145)], INK)
    polygon([(175, 160), (185, 160), (180, 145)], INK)
    polygon([(195, 160), (205, 160), (200, 145)], INK)


def pop_art_cover_page(page):
    commands = [rect(0, 0, PAGE_W, PAGE_H, PINK)]
    for row in range(3):
        for col in range(3):
            commands.append(circle(22 + col * 12, 520 + row * 12, 2.5, DARK_PINK))
            commands.append(circle(302 + col * 12, 82 + row * 12, 2.5, DARK_PINK))
    starburst(commands, 180, 430, 125, 95, 14, YELLOW)
    draw_centered_text(commands, 405, "ZACK!", 64, "F2", INK)
    draw_centered_text(commands, 350, "WEG DAMIT!", 24, "F2", INK)
    pop_art_monster(commands)
    commands.append(rect(10, 10, 340, 50, WHITE))
    commands.append(line(10, 60, 350, 60, INK, 3))
    draw_text(commands, 28, 40, "WENIGER ABBUCHEN. MEHR LEBEN.", 9, "F2", INK)
    draw_text(commands, 28, 24, "DER ABO- & VERTRAGS-KILLER | 120 SEITEN | 5 × 8 INCH", 7, "F1", INK)
    commands.append(rect(0, 0, PAGE_W, 10, INK))
    commands.append(rect(0, PAGE_H - 10, PAGE_W, 10, INK))
    commands.append(rect(0, 0, 10, PAGE_H, INK))
    commands.append(rect(PAGE_W - 10, 0, 10, PAGE_H, INK))
    return "".join(commands)


def cover_page(page, number, mono=False):
    if not mono:
        return pop_art_cover_page(page)
    commands = [rect(0, 0, PAGE_W, PAGE_H, WHITE)]
    commands.append(rect(0, 0, PAGE_W, 18, INK))
    draw_text(commands, 28, 532, "DER ABO- & VERTRAGS-KILLER", 9, "F2", INK)
    for index, row in enumerate(["ZACK!", "WEG", "DAMIT!"]):
        color = GREY if index == 1 else INK
        draw_text(commands, 28, 460 - index * 48, row, 43, "F2", color)
    commands.append(rect(24, 286, 312, 34, LIGHT_GREY))
    draw_text(commands, 28, 298, "Weniger Abbuchen. Mehr Leben.", 14, "F2", INK)
    body_rows = wrap_text(page["body"][1], 10, 280)
    y = 262
    for row in body_rows:
        draw_text(commands, 28, y, row, 10, "F1", INK)
        y -= 14
    commands.append(rect(28, 214, 142, 28, LIGHT_GREY))
    draw_text(commands, 38, 224, "DEIN ABO-CHECK", 9, "F2", INK)
    draw_mascot(commands, 268, 100, 1.55)
    y = 150
    for field in page["fields"]:
        draw_text(commands, 28, y, field, 8, "F2", INK)
        commands.append(line(28, y - 12, 190, y - 12, INK, 0.8))
        y -= 34
    draw_text(commands, 28, 34, "120 SEITEN | 5 × 8 INCH | SCHWARZ-WEISS", 7.5, "F2", INK)
    draw_text(commands, 292, 34, f"{number:03d}", 7, "F1", INK)
    return "".join(commands)


def section_page(page, number):
    commands = [rect(0, 0, PAGE_W, PAGE_H, WHITE)]
    commands.append(rect(0, 0, 12, PAGE_H, INK))
    draw_text(commands, 32, 524, page["kicker"], 9, "F2", INK)
    title_size = 28 if len(page["title"]) < 28 else 23
    y = 456
    for row in wrap_text(page["title"], title_size, 290, True):
        draw_text(commands, 32, y, row, title_size, "F2", INK)
        y -= title_size + 6
    y -= 20
    for block in page["body"]:
        y = draw_wrapped(commands, 32, y, block, 11, 286, 16, "F1", INK)
        y -= 8
    if page["note"]:
        note_rows = wrap_text(page["note"], 10, 270)
        box_y = 106
        commands.append(rect(32, box_y, 286, len(note_rows) * 14 + 20, INK))
        ny = box_y + len(note_rows) * 14 + 8
        for row in note_rows:
            draw_text(commands, 46, ny, row, 10, "F2", WHITE)
            ny -= 14
    draw_mascot(commands, 278, 62, 0.85)
    draw_text(commands, 32, 34, "ZACK! WEG DAMIT!", 8, "F2", INK)
    draw_text(commands, 292, 34, f"{number:03d} / {TOTAL_PAGES}", 8, "F1", GREY)
    return "".join(commands)


def final_page(page, number):
    commands = [rect(0, 0, PAGE_W, PAGE_H, WHITE)]
    commands.append(rect(0, PAGE_H - 8, PAGE_W, 8, INK))
    draw_text(commands, 28, 532, "ZACK! WEG DAMIT!", 9, "F2", INK)
    y = 466
    for row in wrap_text(page["title"], 28, 300, True):
        draw_text(commands, 28, y, row, 28, "F2", INK)
        y -= 34
    y -= 12
    for block in page["body"]:
        y = draw_wrapped(commands, 28, y, block, 11, 296, 16, "F1", INK)
        y -= 8
    draw_mascot(commands, 266, 190, 1.25)
    for field in page["fields"]:
        draw_text(commands, 28, y, field, 9, "F2", INK)
        commands.append(line(28, y - 12, 220, y - 12, INK, 0.8))
        y -= 36
    note_rows = wrap_text(page["note"], 9, 280)
    box_height = len(note_rows) * 12 + 16
    box_y = 48
    commands.append(rect(28, box_y, 304, box_height, INK))
    ny = box_y + box_height - 16
    for row in note_rows:
        draw_text(commands, 40, ny, row, 9, "F2", WHITE)
        ny -= 12
    draw_text(commands, 28, 30, "120 SEITEN | DEIN ABO-CHECK", 7.5, "F2", INK)
    draw_text(commands, 292, 30, f"{number:03d}", 7, "F1", GREY)
    return "".join(commands)


def page_stream(page, number):
    if page["style"] == "cover":
        return cover_page(page, number)
    if page["style"] == "section":
        return section_page(page, number)
    if page["style"] == "final":
        return final_page(page, number)
    return standard_page(page, number)


def back_cover_page(number=2):
    commands = [rect(0, 0, PAGE_W, PAGE_H, TURQUOISE)]
    draw_text(commands, 28, 500, "DEIN GELD.", 38, "F2", INK)
    draw_text(commands, 28, 452, "DEINE REGELN.", 38, "F2", INK)
    body = "120 Seiten mit Abo-Check, Fristenkalender, Kündigungsvorlagen und 30-Tage-Plan."
    y = 370
    for row in wrap_text(body, 11, 290):
        draw_text(commands, 28, y, row, 11, "F1", INK)
        y -= 16
    commands.append(rect(28, 274, 230, 30, YELLOW))
    draw_text(commands, 38, 284, "SCHWARZ-WEISS INNENLEBEN", 9, "F2", INK)
    starburst(commands, 270, 130, 62, 46, 12, PINK)
    draw_centered_text(commands, 118, "ZACK!", 24, "F2", INK, center=270)
    draw_text(commands, 28, 34, "120 SEITEN | 5 × 8 INCH", 7.5, "F2", INK)
    commands.append(rect(0, 0, PAGE_W, 10, INK))
    commands.append(rect(0, PAGE_H - 10, PAGE_W, 10, INK))
    commands.append(rect(0, 0, 10, PAGE_H, INK))
    commands.append(rect(PAGE_W - 10, 0, 10, PAGE_H, INK))
    return "".join(commands)


def build_pdf(streams):
    count = len(streams)
    objects = [None] * (6 + count * 2)
    kids = []
    for index, stream_text in enumerate(streams):
        page_obj = 6 + index * 2
        content_obj = page_obj + 1
        kids.append(f"{page_obj} 0 R")
        stream = stream_text.encode("ascii")
        objects[page_obj] = (
            f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {PAGE_W} {PAGE_H}] "
            f"/Resources << /Font << /F1 3 0 R /F2 4 0 R /F3 5 0 R >> >> "
            f"/Contents {content_obj} 0 R >>"
        ).encode("ascii")
        objects[content_obj] = b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"endstream"
    objects[1] = b"<< /Type /Catalog /Pages 2 0 R >>"
    objects[2] = f"<< /Type /Pages /Kids [{' '.join(kids)}] /Count {count} >>".encode("ascii")
    objects[3] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica /Encoding /WinAnsiEncoding >>"
    objects[4] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold /Encoding /WinAnsiEncoding >>"
    objects[5] = b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Oblique /Encoding /WinAnsiEncoding >>"
    output = bytearray(b"%PDF-1.4\n%\xe2\xe3\xcf\xd3\n")
    offsets = [0]
    for number in range(1, len(objects)):
        offsets.append(len(output))
        output.extend(f"{number} 0 obj\n".encode("ascii"))
        output.extend(objects[number])
        output.extend(b"\nendobj\n")
    xref = len(output)
    output.extend(f"xref\n0 {len(objects)}\n".encode("ascii"))
    output.extend(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.extend(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.extend(
        f"trailer\n<< /Size {len(objects)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode("ascii")
    )
    return bytes(output)


def interior_streams():
    streams = [cover_page(PAGES[0], 1, mono=True)]
    for index in range(1, TOTAL_PAGES):
        streams.append(page_stream(PAGES[index], index + 1))
    return streams


def cover_streams():
    return [cover_page(PAGES[0], 1), back_cover_page(2)]


def field_markdown(field):
    return f"**{field}:**\n\n____________________"


def build_markdown():
    output = [
        "# ZACK! WEG DAMIT! – Der Abo- & Vertrags-Killer",
        "",
        "Vollständiges Manuskript für 120 Seiten im Taschenbuchformat 5 × 8 inch (127 × 178 mm).",
        "",
    ]
    for number, page in enumerate(PAGES, 1):
        output.extend([f"## Seite {number}: {page['title']}", ""])
        if page["kicker"]:
            output.extend([f"**{page['kicker']}**", ""])
        for block in page["body"]:
            output.extend([block, ""])
        if page["table"]:
            table = page["table"]
            output.append("| " + " | ".join(table["headers"]) + " |")
            output.append("| " + " | ".join(["---"] * len(table["headers"])) + " |")
            for row in table["rows"]:
                output.append("| " + " | ".join(row) + " |")
            output.append("")
        for field in page["fields"]:
            output.extend([field_markdown(field), ""])
        for _ in range(page["lines"]):
            output.extend(["____________________", ""])
        if page["note"]:
            output.extend([f"> {page['note']}", ""])
    return "\n".join(output).rstrip() + "\n"


def main():
    (ROOT / "manuscript.md").write_text(build_markdown(), encoding="utf-8")
    (ROOT / "ZACK_WEG_DAMIT.pdf").write_bytes(build_pdf(interior_streams()))
    (ROOT / "ZACK_WEG_DAMIT_COVER.pdf").write_bytes(build_pdf(cover_streams()))
    print(f"Created {TOTAL_PAGES} interior pages and 2 cover pages")
    print(f"Markdown: {ROOT / 'manuscript.md'}")
    print(f"Interior PDF: {ROOT / 'ZACK_WEG_DAMIT.pdf'}")
    print(f"Cover PDF: {ROOT / 'ZACK_WEG_DAMIT_COVER.pdf'}")


if __name__ == "__main__":
    main()
