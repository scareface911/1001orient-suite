#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Replace the German planner previews in the Etsy listing images with the
matching pages of the English PDFs and fix the remaining German hints.

Run on a GitHub Actions runner (see .github/workflows/render-en-listings.yml):
    python tools/render_en_listings.py --en-dir build/en --out-dir etsy-listing
"""
import argparse
import json
import os
import re
import sys
import urllib.request

import cv2
import numpy as np
import fitz  # PyMuPDF
from PIL import Image, ImageDraw, ImageFont

FONT_URLS = [
    "https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-ExtraBold.ttf",
    "https://raw.githubusercontent.com/google/fonts/main/ofl/montserrat/Montserrat-ExtraBold.ttf",
]
BG = (13, 35, 51)

# ----------------------------------------------------------------------------
# Preview configuration. Order = detection order (rows top->bottom, left->right).
# Each keyword list is matched against the normalized text of each English PDF
# page; the footer page number read by OCR is a strong tie-breaker.
PREVIEWS = {
    "02_bundle1_DE.jpg": dict(bundle="Bundle_1", n=11, kw=[
        ["future log"], ["monthly overview"], ["january 2027"],
        ["goals by life area", "life area"],
        ["master list"], ["habit cards"],
        ["bachelor party"],
        ["moscow", "prioritization"],
        ["decisions"], ["weekly plan", "office planner"], ["breaks", "movement"],
    ]),
    "03_bundle2_DE.jpg": dict(bundle="Bundle_2", n=8, kw=[
        ["monthly budget"], ["expense tracker"], ["contracts"],
        ["net worth", "total assets", "wealth"],
        ["expense overview", "expenses"],
        ["participant list", "attendance"],
        ["project plan", "milestones"], ["cover letter", "job applications"],
    ]),
    "04_bundle3_DE.jpg": dict(bundle="Bundle_3", n=9, kw=[
        ["blood sugar", "measurements"], ["workout", "endurance"],
        ["health overview"], ["reorder", "stock", "medication plan"],
        ["feelings", "wellbeing"], ["tarot", "five card", "card spread"],
        ["care profile", "care network"], ["family profile"],
        ["living profile", "accessible"],
    ]),
    "05_bundle4_DE.jpg": dict(bundle="Bundle_4", n=13, kw=[
        ["recipe card"], ["household plan", "household"],
        ["device inventory", "home inventory"],
        ["weekly overview", "weekly home"], ["packing list"],
        ["fertilizer", "plants"], ["sustainability"],
        ["travel overview", "travel planner"],
        ["budget & costs", "budget and costs"],
        ["home pharmacy", "emergency binder"],
        ["security base", "digital safety"],
        ["learning goals", "study planner"], ["event overview"],
    ]),
    "06_einblicke_DE.jpg": dict(bundle=None, n=6, kw=[
        {"bundle": "Bundle_2", "k": ["monthly budget"]},
        {"bundle": "Bundle_4", "k": ["recipe card"]},
        {"bundle": "Bundle_3", "k": ["workout", "endurance"]},
        {"bundle": "Bundle_4", "k": ["bookings", "reservations", "travel overview"]},
        {"bundle": "Bundle_1", "k": ["habit cards"]},
        {"bundle": "Bundle_3", "k": ["reorder", "stock", "medication plan"]},
    ]),
    "07_kalender_2027_DE.jpg": dict(bundle="Bundle_1", n=2, kw=[
        ["year at a glance", "year overview", "calendar overview"],
        ["january 2027"],
    ]),
}

# Subtitle / hint line fixes per image, applied after preview replacement.
TEXT_FIXES = {
    "02_bundle1_DE.jpg": [("German", "English")],
    "03_bundle2_DE.jpg": [("German", "English")],
    "04_bundle3_DE.jpg": [("German", "English")],
    "05_bundle4_DE.jpg": [("German", "English")],
    "08_das_bekommst_du_DE.jpg": [("GERMAN", "ENGLISH")],
}
OUTPUT_NAMES = {k: k.replace("_DE.jpg", "_EN.jpg") for k in
                set(PREVIEWS) | set(TEXT_FIXES)}


def norm(s):
    return re.sub(r"[^a-z0-9& ]+", " ", s.lower()).strip()


def detect_quads(img, expected, min_ratio=0.005):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, mask = cv2.threshold(gray, 195, 255, cv2.THRESH_BINARY)
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, cv2.getStructuringElement(
        cv2.MORPH_RECT, (25, 25)))
    cnts, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    h_img, w_img = gray.shape
    quads = []
    for c in cnts:
        if cv2.contourArea(c) < min_ratio * w_img * h_img:
            continue
        peri = cv2.arcLength(c, True)
        approx = cv2.approxPolyDP(c, 0.02 * peri, True)
        if len(approx) == 4 and cv2.isContourConvex(approx):
            quad = approx.reshape(4, 2).astype(np.float32)
        else:
            x, y, w, h = cv2.boundingRect(c)
            quad = np.array([[x, y], [x + w, y], [x + w, y + h], [x, y + h]],
                            dtype=np.float32)
        quads.append(quad)
    quads.sort(key=lambda q: (round(q[:, 1].mean() / (h_img * 0.18)),
                              q[:, 0].mean()))
    status = "OK" if not expected or len(quads) == expected else "MISMATCH"
    print(f"  detected {len(quads)} previews (expected {expected}) [{status}]")
    return quads


class Corpus:
    """All English PDF pages, grouped per bundle, with extracted text."""

    def __init__(self, en_dir):
        self.pages = {}  # bundle -> list of (page_image, normalized_text)
        for root, _, files in os.walk(en_dir):
            for f in sorted(files):
                if not f.lower().endswith(".pdf"):
                    continue
                path = os.path.join(root, f)
                m = re.search(r"(Bundle_\d)", path)
                if not m:
                    continue
                bundle = m.group(1)
                doc = fitz.open(path)
                for page in doc:
                    pix = page.get_pixmap(matrix=fitz.Matrix(200 / 72, 200 / 72))
                    arr = np.frombuffer(pix.samples, np.uint8).reshape(
                        pix.height, pix.width, pix.n)
                    if pix.n == 4:
                        arr = cv2.cvtColor(arr, cv2.COLOR_RGBA2BGR)
                    else:
                        arr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)
                    self.pages.setdefault(bundle, []).append(
                        (arr, norm(page.get_text())))
                doc.close()
        for b, pages in sorted(self.pages.items()):
            print(f"  corpus {b}: {len(pages)} pages")


def ocr_footer_page(preview):
    """Read the footer page number like '04 / 25' from a preview crop."""
    try:
        import pytesseract
    except ImportError:
        return None
    h = preview.shape[0]
    footer = preview[int(h * 0.93):, :]
    txt = pytesseract.image_to_string(footer, config="--psm 6")
    m = re.search(r"(\d{1,2})\s*/\s*\d{1,2}", txt)
    return int(m.group(1)) if m else None


def find_page(corpus, bundle, keywords, footer_no):
    pages = corpus.pages.get(bundle, [])
    best, best_score = None, 0.0
    for idx, (img, text) in enumerate(pages):
        score = 0.0
        for kw in keywords:
            for variant in kw if isinstance(kw, list) else [kw]:
                nv = norm(variant)
                if nv and nv in text:
                    score += 1.0
        if footer_no is not None:
            n = idx + 1
            if n == footer_no:
                score += 2.0
            elif abs(n - footer_no) <= 1:
                score += 0.5
        if score > best_score:
            best_score, best = score, idx
    return best, best_score


def warp_into(img, quad, page_bgr, feather=5):
    ph, pw = page_bgr.shape[:2]
    src = np.array([[0, 0], [pw, 0], [pw, ph], [0, ph]], dtype=np.float32)
    M = cv2.getPerspectiveTransform(src, quad.astype(np.float32))
    warped = cv2.warpPerspective(page_bgr, M, (img.shape[1], img.shape[0]),
                                 flags=cv2.INTER_AREA,
                                 borderMode=cv2.BORDER_CONSTANT,
                                 borderValue=(0, 0, 0))
    mask = np.zeros(img.shape[:2], np.uint8)
    cv2.fillPoly(mask, [quad.astype(np.int32)], 255)
    mask = cv2.GaussianBlur(mask, (feather * 2 + 1, feather * 2 + 1), 0)
    m3 = cv2.cvtColor(mask, cv2.COLOR_GRAY2BGR).astype(np.float32) / 255.0
    return (img.astype(np.float32) * (1 - m3)
            + warped.astype(np.float32) * m3).astype(np.uint8)


def ocr_words(pil_img):
    from pytesseract import Output, image_to_data
    data = image_to_data(pil_img, output_type=Output.DICT)
    words = []
    for i in range(len(data["text"])):
        t = data["text"][i].strip()
        if t and int(data["conf"][i]) > 40:
            words.append(dict(t=t, x=data["left"][i], y=data["top"][i],
                              w=data["width"][i], h=data["height"][i],
                              line=data["line_num"][i],
                              block=data["block_num"][i],
                              par=data["par_num"][i]))
    return words


def median_bright_color(img, x, y, w, h):
    roi = img[max(0, y):y + h, max(0, x):x + w]
    flat = roi.reshape(-1, 3)
    lum = flat.astype(int).sum(axis=1)
    bright = flat[lum > np.percentile(lum, 80)]
    if len(bright) == 0:
        return (255, 255, 255)
    return tuple(int(v) for v in np.median(bright, axis=0))


def bg_color(img, x, y, w, h):
    pad = 12
    region = img[max(0, y - pad):y + h + pad, max(0, x - pad):x + w + pad]
    flat = region.reshape(-1, 3)
    lum = flat.astype(int).sum(axis=1)
    dark = flat[lum < np.percentile(lum, 40)]
    if len(dark) == 0:
        return BG
    return tuple(int(v) for v in np.median(dark, axis=0))


def apply_text_fixes(bgr, fixes, font_path):
    pil = Image.fromarray(cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB))
    words = ocr_words(pil)
    lines = {}
    for wd in words:
        lines.setdefault((wd["block"], wd["par"], wd["line"]), []).append(wd)
    for old, new in fixes:
        for key, ws in lines.items():
            joined = " ".join(w["t"] for w in sorted(ws, key=lambda w: w["x"]))
            if re.search(rf"\b{re.escape(old)}\b", joined, re.IGNORECASE):
                new_line = re.sub(rf"\b{re.escape(old)}\b", new, joined,
                                  flags=re.IGNORECASE)
                x0 = min(w["x"] for w in ws)
                y0 = min(w["y"] for w in ws)
                x1 = max(w["x"] + w["w"] for w in ws)
                y1 = max(w["y"] + w["h"] for w in ws)
                color = median_bright_color(bgr, x0, y0, x1 - x0, y1 - y0)
                bgc = bg_color(bgr, x0, y0, x1 - x0, y1 - y0)
                pad = 8
                draw = ImageDraw.Draw(pil)
                draw.rectangle([x0 - pad, y0 - pad, x1 + pad, y1 + pad],
                               fill=bgc)
                size = max(10, int((y1 - y0) * 0.92))
                font = ImageFont.truetype(font_path, size)
                bbox = draw.textbbox((0, 0), new_line, font=font)
                tw = bbox[2] - bbox[0]
                cx = (x0 + x1) // 2
                draw.text((cx - tw // 2 - bbox[0], y0 - bbox[1]), new_line,
                          font=font, fill=color)
                print(f"  text fix: '{joined}' -> '{new_line}'")
                break
        else:
            print(f"  WARNING: text '{old}' not found by OCR")
    return cv2.cvtColor(np.array(pil), cv2.COLOR_RGB2BGR)


def verify(img, name):
    try:
        import pytesseract
    except ImportError:
        return
    txt = pytesseract.image_to_string(img, lang="deu+eng").lower()
    hits = [w for w in ("uebersicht", "mein ", "planung", "und ") if w in txt]
    print(f"  verify {name}: German markers: {hits if hits else 'none'}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--listing-dir", default="etsy-listing")
    ap.add_argument("--en-dir", default="build/en")
    ap.add_argument("--out-dir", default="etsy-listing")
    ap.add_argument("--font", default="build/Poppins-ExtraBold.ttf")
    ap.add_argument("--skip-text-fixes", action="store_true")
    args = ap.parse_args()

    if not os.path.isfile(args.font):
        os.makedirs(os.path.dirname(args.font) or ".", exist_ok=True)
        for url in FONT_URLS:
            try:
                print("downloading font", url)
                urllib.request.urlretrieve(url, args.font)
                break
            except Exception as e:
                print("  font download failed:", e)

    corpus = Corpus(args.en_dir)
    report = {}
    for name, cfg in PREVIEWS.items():
        src = os.path.join(args.listing_dir, name)
        if not os.path.isfile(src):
            print(f"SKIP missing {name}")
            continue
        print(f"== {name}")
        img = cv2.imread(src)
        quads = detect_quads(img, cfg["n"])
        results = []
        for i, quad in enumerate(quads):
            x, y, w, h = cv2.boundingRect(quad.astype(np.int32))
            preview = img[y:y + h, x:x + w]
            footer = ocr_footer_page(preview)
            if cfg.get("bundle"):
                bundle = cfg["bundle"]
                kws = cfg["kw"][i] if i < len(cfg["kw"]) else []
            else:
                entry = cfg["kw"][i] if i < len(cfg["kw"]) else {"bundle": None, "k": []}
                bundle, kws = entry["bundle"], entry["k"]
            if bundle is None:
                print(f"  preview {i+1}: no bundle configured, skipped")
                results.append(dict(i=i + 1, ok=False))
                continue
            idx, score = find_page(corpus, bundle, kws, footer)
            if idx is None or score <= 0:
                print(f"  preview {i+1}: NO MATCH (footer={footer})")
                results.append(dict(i=i + 1, ok=False, footer=footer))
                continue
            page_img = corpus.pages[bundle][idx][0]
            img = warp_into(img, quad, page_img)
            print(f"  preview {i+1}: {bundle} page {idx+1} "
                  f"(score={score}, footer={footer})")
            results.append(dict(i=i + 1, ok=True, page=idx + 1, score=score))
        if not args.skip_text_fixes:
            img = apply_text_fixes(img, TEXT_FIXES.get(name, []), args.font)
        out = os.path.join(args.out_dir, OUTPUT_NAMES[name])
        os.makedirs(args.out_dir, exist_ok=True)
        cv2.imwrite(out, img, [cv2.IMWRITE_JPEG_QUALITY, 92])
        verify(img, OUTPUT_NAMES[name])
        report[name] = results

    with open(os.path.join(args.out_dir, "render_report.json"), "w") as fh:
        json.dump(report, fh, indent=2)
    ok = sum(1 for r in report.values() for e in r if e.get("ok"))
    total = sum(len(r) for r in report.values())
    print(f"DONE: {ok}/{total} previews replaced")
    if ok < total:
        sys.exit(2)


if __name__ == "__main__":
    main()
