"""Generate 5 minimalist Datawrapper / OWID editorial figures for YDT Analiz.

Reads ONLY aggregate CSV files from `<repo_root>/data/` and writes PNG (220 dpi) + SVG
figures into `<repo_root>/charts/`.

Requirements: Python 3.10+ and Matplotlib (`pip install matplotlib`).
Typography uses Georgia / Segoe UI when installed, falling back to DejaVu Serif / DejaVu Sans.

Usage:
    python charts/build_charts.py                # defaults to repository root (parent of charts/)
    python charts/build_charts.py path/to/root   # optional custom root containing data/
"""
from __future__ import annotations

import csv
import sys
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from statistics import mean

from matplotlib import rcParams
from matplotlib.figure import Figure
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
DEFAULT_ROOT = HERE.parent

# EnglishAFL warm-paper & terracotta palette (Datawrapper / FT minimalist discipline).
BG = "#f8f7f4"
GRID = "#e6e2d9"
AXIS = "#b9b2a8"
INK = "#222222"
INK_MUTED = "#66605a"
INK_FAINT = "#8f8880"
ACCENT = "#c55a47"
ACCENT_BAND = "#f6e5df"
SLATE = "#48605e"
SAND = "#d2cbc0"

SERIF = ["Georgia", "DejaVu Serif"]
SANS = ["Segoe UI", "DejaVu Sans"]


def fmt_tr(val: float, decimals: int = 0) -> str:
    """Format numbers with Turkish thousands dot, decimal comma, and standard half-up rounding."""
    q = Decimal("1") if decimals == 0 else Decimal("1." + "0" * decimals)
    d = Decimal(str(val)).quantize(q, rounding=ROUND_HALF_UP)
    if decimals == 0:
        return f"{int(d):,}".replace(",", ".")
    s = f"{d:,.{decimals}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def load_csv(data_dir: Path, name: str) -> list[dict[str, str]]:
    with (data_dir / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def init_rc():
    rcParams.update({
        "svg.fonttype": "path",
        "svg.hashsalt": "ydt-analiz-v4",
        "font.family": "sans-serif",
        "font.sans-serif": SANS,
        "font.serif": SERIF,
        "text.color": INK,
        "axes.edgecolor": AXIS,
        "axes.labelcolor": INK_MUTED,
        "xtick.color": INK_MUTED,
        "ytick.color": INK_MUTED,
    })


def make_canvas(width: float, height: float, title: str, subtitle: str, source: str) -> Figure:
    """Create a borderless, chrome-free editorial canvas with a single terracotta top tab."""
    fig = Figure(figsize=(width, height), facecolor=BG)
    tab_y = 1.0 - 0.28 / height
    fig.add_artist(Rectangle((0.048, tab_y), 0.44 / width, 0.048 / height, transform=fig.transFigure,
                             facecolor=ACCENT, edgecolor="none"))
    fig.text(0.048, 1.0 - 0.42 / height, title, fontsize=18.0, fontweight="bold", color=INK,
             fontfamily=SERIF, va="top", ha="left")
    fig.text(0.048, 1.0 - 0.80 / height, subtitle, fontsize=10.5, color=INK_MUTED,
             fontfamily=SANS, va="top", ha="left")
    fig.text(0.048, 0.19 / height, source, fontsize=8.8, color=INK_FAINT,
             fontfamily=SANS, va="center", ha="left")
    fig.text(0.952, 0.19 / height, "englishafl.site · CC BY 4.0", fontsize=8.8, color=INK_FAINT,
             fontfamily=SANS, va="center", ha="right")
    return fig


def clean_axes(ax, grid_axis: str = "y"):
    ax.set_facecolor(BG)
    for sp in ("top", "right", "left", "bottom"):
        ax.spines[sp].set_visible(False)
    ax.tick_params(length=0, pad=7, labelsize=10.0)
    ax.grid(False)
    if grid_axis in ("x", "y", "both"):
        ax.grid(True, axis=grid_axis, color=GRID, linewidth=0.85, zorder=0)
    ax.set_axisbelow(True)


def save_fig(fig: Figure, out_dir: Path, stem: str, title: str):
    out_dir.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_dir / f"{stem}.png", dpi=220, facecolor=BG)
    fig.savefig(out_dir / f"{stem}.svg", facecolor=BG, metadata={"Date": None, "Title": title})


# ── 01. Booklet length (9-year stacked bars) ──────────────────────────────────
def chart_01_booklet_length(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "yillik_kelime_sayilari.csv")
    years = [int(r["yil"]) for r in rows]
    choices = [int(r["tum_secenekler"]) for r in rows]
    stems = [int(r["soru_kokleri"]) for r in rows]
    passages = [int(r["okuma_parcalari"]) + int(r["cloze"]) for r in rows]
    totals = [int(r["toplam_unicode"]) for r in rows]
    delta = mean(totals[6:]) - mean(totals[:6])
    ch_share = 100.0 * (mean(choices[6:]) - mean(choices[:6])) / delta

    fig = make_canvas(
        9.6, 5.1,
        "YDT kitapçığının yarısından fazlası seçenek metinleri",
        f"Yıllık İngilizce kelime sayısı · 2024–2026 artışı (+{fmt_tr(delta)}) büyük ölçüde seçeneklerden (%{fmt_tr(ch_share, 0)})",
        "Kaynak: EnglishAFL · 9 İngilizce YDT (NFKC Unicode; ortak parçalar bir kez)",
    )

    ax = fig.add_axes([0.075, 0.145, 0.720, 0.610])
    clean_axes(ax, "y")
    xs = list(range(len(years)))
    w = 0.62

    ax.bar(xs, choices, width=w, color=ACCENT, zorder=3)
    ax.bar(xs, stems, bottom=choices, width=w, color=SLATE, zorder=3)
    bot_p = [c + s for c, s in zip(choices, stems)]
    ax.bar(xs, passages, bottom=bot_p, width=w, color=SAND, zorder=3)

    ax.set_xlim(-0.55, 8.55)
    ax.set_ylim(0, 10450)
    ax.set_yticks([0, 2500, 5000, 7500, 10000])
    ax.set_yticklabels(["0", "2.500", "5.000", "7.500", "10.000"], fontsize=9.4)
    ax.set_xticks(xs)
    ax.set_xticklabels([str(y) for y in years], fontsize=10.2, color=INK)
    ax.axhline(0, color=AXIS, linewidth=1.0, zorder=4)

    for x, tot, y in zip(xs, totals, years):
        ax.text(x, tot + 170, fmt_tr(tot), ha="center", va="bottom", fontsize=9.5,
                fontweight="bold" if y >= 2024 else "normal",
                color=INK if y >= 2024 else INK_MUTED)

    ax.plot([5.65, 8.35], [9380, 9380], color=ACCENT, linewidth=1.2, zorder=4)
    ax.text(7.0, 9500, f"2024–2026 ort. {fmt_tr(mean(totals[6:]))}", ha="center", va="bottom",
            fontsize=9.4, fontweight="bold", color=ACCENT)
    ax.plot([-0.35, 5.35], [8350, 8350], color=AXIS, linewidth=1.0, linestyle="--", zorder=4)
    ax.text(2.5, 8500, f"2018–2023 ort. {fmt_tr(mean(totals[:6:]))}", ha="center", va="bottom",
            fontsize=9.2, color=INK_MUTED)

    c26, s26, p26 = choices[-1], stems[-1], passages[-1]
    ax.text(8.56, c26 / 2, f"Seçenekler\n{fmt_tr(c26)} (2026)", va="center", ha="left",
            fontsize=9.8, fontweight="bold", color=ACCENT)
    ax.text(8.56, c26 + s26 / 2, f"Soru kökleri\n{fmt_tr(s26)}", va="center", ha="left",
            fontsize=9.8, fontweight="bold", color=SLATE)
    ax.text(8.56, c26 + s26 + p26 / 2, f"Okuma + Cloze\n{fmt_tr(p26)}", va="center", ha="left",
            fontsize=9.8, fontweight="bold", color=INK_MUTED)

    save_fig(fig, out_dir, "01-kitapcik-uzunlugu", "YDT kitapçığında yıllık İngilizce kelime dağılımı (2018-2026)")


# ── 02. Section text anatomy (average printed English words per question) ─────
def chart_02_section_anatomy(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "bolum_metin_yapisi.csv")

    display_names = {
        "paragraph_completion": "Paragraf tamamlama (59–63)",
        "restatement": "Yakın anlamlı cümle (49–53)",
        "dialogue_completion": "Diyalog tamamlama (44–48)",
        "situation": "Duruma uygun ifade (54–58)",
        "reading_comprehension": "Okuma parçaları (29–43)",
        "sentence_completion": "Cümle tamamlama (21–28)",
        "cloze_test": "Cloze testi (16–20)",
        "first_15": "Kelime ve dil bilgisi (1–15)",
        "translation_tr_en": "TR → EN çeviri · yalnız şıklar (70–75)",
        "irrelevant_sentence": "Anlam bozan · yalnız paragraf (76–80)",
        "translation_en_tr": "EN → TR çeviri · yalnız kök (64–69)",
    }

    def num(s: str) -> float:
        return float(s) if s != "" else 0.0

    two_sided = [r for r in rows if r["yapi_notu"] in ("standard", "shared_no_stems")]
    one_sided = [r for r in rows if r["yapi_notu"] not in ("standard", "shared_no_stems")]
    two_sided.sort(key=lambda r: float(r["soru_basi_toplam"]), reverse=True)
    one_sided.sort(key=lambda r: float(r["soru_basi_toplam"]), reverse=True)

    fig = make_canvas(
        9.8, 6.2,
        "Soru başına en yoğun metin paragraf tamamlamada",
        "Bölümlere göre ortalama basılı İngilizce kelime/soru · Ortak metin bağlı olduğu sorulara bölündü (2018–2026)",
        "Kaynak: EnglishAFL · 9 İngilizce YDT (720 soru, NFKC Unicode; 5 okuma parçası toplam metnin %11,7’si)",
    )

    y_key = 0.805
    for x0, col, lbl in (
        (0.048, SAND, "Ortak metin (parça / cloze)"),
        (0.320, SLATE, "Soru kökü ve bağlam"),
        (0.545, ACCENT, "Seçenekler"),
    ):
        fig.add_artist(Rectangle((x0, y_key - 0.007), 0.014, 0.019, transform=fig.transFigure, facecolor=col, edgecolor="none"))
        fig.text(x0 + 0.020, y_key + 0.002, lbl, fontsize=9.5, color=INK_MUTED, va="center", ha="left")

    ax = fig.add_axes([0.335, 0.105, 0.615, 0.655])
    clean_axes(ax, "x")

    # Y coordinates: top 8 two-sided at 11.2..4.2, divider + micro-header, bottom 3 at 2.0..0.0
    y_top = [4.2 + (len(two_sided) - 1 - i) for i in range(len(two_sided))]
    y_bot = [len(one_sided) - 1 - i for i in range(len(one_sided))]
    all_rows = two_sided + one_sided
    all_y = y_top + y_bot

    for r, yp in zip(all_rows, all_y):
        sh = num(r["soru_basi_ortak"])
        st = num(r["soru_basi_kok"])
        op = num(r["soru_basi_secenek"])
        tot = float(r["soru_basi_toplam"])
        left = 0.0
        if sh > 0:
            ax.barh(yp, sh, left=left, height=0.62, color=SAND, zorder=3)
            left += sh
        if st > 0:
            ax.barh(yp, st, left=left, height=0.62, color=SLATE, zorder=3)
            left += st
        if op > 0:
            ax.barh(yp, op, left=left, height=0.62, color=ACCENT, zorder=3)

        code = r["grup_kodu"]
        extra = ""
        if code in ("restatement", "sentence_completion"):
            opt_pct = round(100.0 * op / tot)
            extra = f"  (%{opt_pct} şık)"
        bold = code in ("paragraph_completion", "restatement")
        ax.text(tot + 2.8, yp, f"{fmt_tr(tot, 1)}{extra}", va="center", ha="left",
                fontsize=9.3, fontweight="bold" if bold else "normal",
                color=INK if bold else INK_MUTED)

    # Subtle hairline separator and micro-header for structurally asymmetric sections
    ax.axhline(3.22, color=AXIS, linewidth=0.9, linestyle="-", zorder=2)
    ax.text(0.0, 2.68, "Tek taraflı İngilizce bölümler (diğer taraf Türkçe veya Romen rakamı)",
            fontsize=8.8, style="italic", color=INK_MUTED, va="center", ha="left")

    ax.set_xlim(0, 212)
    ax.set_ylim(-0.65, 11.85)
    ax.set_xticks([0, 50, 100, 150, 200])
    ax.set_xticklabels(["0", "50", "100", "150", "200 kelime"], fontsize=9.3)
    ax.set_yticks(all_y)
    ax.set_yticklabels([display_names[r["grup_kodu"]] for r in all_rows], fontsize=9.6, color=INK)
    ax.axvline(0, color=AXIS, linewidth=1.0, zorder=4)

    save_fig(fig, out_dir, "02-bolum-metin-yapisi", "YDT bölümlerine göre soru başına İngilizce metin yapısı (2018-2026)")


# ── 03. 45 reading passages scatterplot (passage vs full set length) ──────────
def chart_03_reading_sets(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "okuma_parcalari_45.csv")

    fig = make_canvas(
        9.6, 5.4,
        "Kısa okuma parçası daha az metin demek değil",
        "45 okuma seti (2018–2026) · Aynı uzunluktaki iki parça, kök ve şıklar eklendiğinde 129 kelime ayrışabiliyor",
        "Kaynak: EnglishAFL · 45 YDT okuma parçası (NFKC Unicode; 30/87 aynı yıl içi çiftte sıralama değişir)",
    )

    ax = fig.add_axes([0.092, 0.165, 0.860, 0.605])
    clean_axes(ax, "both")

    focal_keys = {(2018, "41-43"), (2019, "38-40")}
    other_x, other_y = [], []
    by_key = {}
    for r in rows:
        k = (int(r["yil"]), r["sorular"])
        px, py = int(r["parca_kelime"]), int(r["toplam_set_kelime"])
        by_key[k] = (px, py)
        if k not in focal_keys:
            other_x.append(px)
            other_y.append(py)

    ax.scatter(other_x, other_y, s=56, color=SLATE, alpha=0.74, edgecolors=BG, linewidths=0.7, zorder=3)

    # Focal equal-length pair: 2018 (41-43) and 2019 (38-40), both 182 words
    p18 = by_key[(2018, "41-43")]
    p19 = by_key[(2019, "38-40")]
    ax.plot([p18[0], p19[0]], [p19[1], p18[1]], color=ACCENT, linestyle="--", linewidth=1.6, zorder=4)
    ax.scatter([p18[0], p19[0]], [p18[1], p19[1]], s=84, color=ACCENT, edgecolors="#ffffff", linewidths=1.1, zorder=5)

    ax.annotate("2018 (41–43)\n182 → 504 kelime", xy=p18, xytext=(175.5, 514),
                ha="right", va="center", fontsize=9.1, fontweight="bold", color=ACCENT,
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.95, shrinkA=2, shrinkB=5), zorder=6)
    ax.annotate("2019 (38–40)\n182 → 375", xy=p19, xytext=(190.0, 340),
                ha="left", va="center", fontsize=9.1, fontweight="bold", color=ACCENT,
                arrowprops=dict(arrowstyle="-", color=ACCENT, lw=0.95, shrinkA=2, shrinkB=5), zorder=6)
    ax.text(183.6, (p18[1] + p19[1]) / 2 + 4, "129 kelime\nfark", ha="left", va="center",
            fontsize=9.1, fontweight="bold", color=ACCENT, zorder=6)

    # Three additional clean context callouts (no clutter)
    for key, (tx, ty), text, ha in (
        ((2022, "29-31"), (157.5, 466), "2022 Rosetta Taşı\n154 → 417", "left"),
        ((2021, "29-31"), (198.0, 306), "2021 (29–31)\nEn kısa set: 306", "left"),
        ((2024, "38-40"), (210.5, 540), "2024 (38–40)\nEn uzun set: 539", "left"),
    ):
        pt = by_key[key]
        ax.scatter([pt[0]], [pt[1]], s=66, color=INK, edgecolors="#ffffff", linewidths=0.9, zorder=5)
        ax.annotate(text, xy=pt, xytext=(tx, ty), ha=ha, va="center", fontsize=8.9, color=INK,
                    arrowprops=dict(arrowstyle="-", color=AXIS, lw=0.95, shrinkA=2, shrinkB=5), zorder=6)

    ax.set_xlim(146, 236)
    ax.set_ylim(285, 565)
    ax.set_xticks([150, 170, 190, 210, 230])
    ax.set_yticks([300, 350, 400, 450, 500, 550])
    ax.set_xlabel("Okuma parçası uzunluğu (kelime)", fontsize=9.8, color=INK_MUTED, labelpad=8)
    ax.set_ylabel("Toplam okuma seti (parça + 3 kök + 15 şık)", fontsize=9.8, color=INK_MUTED, labelpad=8)

    save_fig(fig, out_dir, "03-okuma-setleri", "45 YDT okuma parçasında parça uzunluğu ve toplam set hacmi (2018-2026)")


# ── 04. Translation similarity (2018-2026) ────────────────────────────────────
def chart_04_translation_similarity(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "ceviri_ve_kisayollar.csv")
    years = [int(r["yil"]) for r in rows]
    en_tr = [float(r["en_tr_jaccard_pct"]) for r in rows]
    tr_en = [float(r["tr_en_jaccard_pct"]) for r in rows]
    peak_year = years[max(range(len(rows)), key=lambda i: en_tr[i])]

    fig = make_canvas(
        9.4, 4.8,
        f"Çeviri seçenekleri birbirine en çok {peak_year}’te benzedi",
        "Seçenek çiftlerinde ortalama kelime ortaklığı (Jaccard %) · 108 soru, 1.080 çift",
        "Kaynak: EnglishAFL · 9 İngilizce YDT (yön başına yılda 6 soru)",
    )

    ax = fig.add_axes([0.078, 0.165, 0.775, 0.595])
    clean_axes(ax, "y")
    ax.axvspan(peak_year - 0.32, peak_year + 0.32, color=ACCENT_BAND, alpha=0.85, zorder=1)
    ax.plot(years, tr_en, color=SLATE, linewidth=2.5, marker="o", markersize=5.8, zorder=4)
    ax.plot(years, en_tr, color=ACCENT, linewidth=2.5, marker="o", markersize=5.8, zorder=5)

    ax.set_xlim(2017.6, 2026.45)
    ax.set_ylim(34, 76)
    ax.set_xticks(years)
    ax.set_xticklabels([str(y) for y in years], fontsize=10.0, color=INK)
    ax.set_yticks([40, 50, 60, 70])
    ax.set_yticklabels(["%40", "%50", "%60", "%70"], fontsize=9.4)

    for y, a, b in zip(years, en_tr, tr_en):
        if y in (2018, 2022, peak_year, 2026):
            ax.text(y, b + 2.0, f"%{fmt_tr(b, 1)}", ha="center", va="bottom",
                    fontsize=9.6 if y == peak_year else 9.0,
                    fontweight="bold" if y == peak_year else "normal", color=SLATE)
        if y in (2018, 2019, peak_year, 2026):
            dy = -2.6 if y != peak_year else -4.2
            ax.text(y, a + dy, f"%{fmt_tr(a, 1)}", ha="center", va="top",
                    fontsize=9.6 if y == peak_year else 9.0,
                    fontweight="bold" if y == peak_year else "normal", color=ACCENT)

    ax.text(2026.25, tr_en[-1], "TR → EN\nİngilizce şıklar", ha="left", va="center",
            fontsize=9.8, fontweight="bold", color=SLATE)
    ax.text(2026.25, en_tr[-1], "EN → TR\nTürkçe şıklar", ha="left", va="center",
            fontsize=9.8, fontweight="bold", color=ACCENT)
    ax.text(peak_year, 35.5, f"{peak_year} zirvesi", ha="center", va="bottom",
            fontsize=9.0, fontweight="bold", color=ACCENT)

    save_fig(fig, out_dir, "04-ceviri-benzerligi", "YDT çeviri seçeneklerinde kelime benzerliği (2018-2026)")


# ── 05. YDT vs YDS reading comparison ─────────────────────────────────────────
def chart_05_ydt_vs_yds(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "ydt_yds_karsilastirma.csv")
    years = [int(r["yil"]) for r in rows]
    ydt_p = [float(r["ydt_parca_ort"]) for r in rows]
    yds_p = [float(r["yds_parca_ort"]) for r in rows]
    ydt_q = [float(r["ydt_soru_basi"]) for r in rows]
    yds_q = [float(r["yds_soru_basi"]) for r in rows]

    fig = make_canvas(
        10.0, 4.9,
        "YDS parçaları uzun, soru başına hacim YDT’de yüksek",
        "Yıllık ortalamalar (ASCII) · YDS parça başına 4, YDT ise 3 soru içerir",
        "Kaynak: EnglishAFL · 9 YDT (45 parça) ve 19 YDS (95 parça / 87 tam blok)",
    )

    y_key = 0.770
    fig.add_artist(Rectangle((0.048, y_key), 0.024, 0.006, transform=fig.transFigure, facecolor=ACCENT, edgecolor="none"))
    fig.text(0.079, y_key + 0.003, "YDT (3 soru/parça)", fontsize=9.7, fontweight="bold", color=ACCENT, va="center")
    fig.add_artist(Rectangle((0.255, y_key), 0.024, 0.006, transform=fig.transFigure, facecolor=SLATE, edgecolor="none"))
    fig.text(0.286, y_key + 0.003, "YDS (4 soru/parça)", fontsize=9.7, fontweight="bold", color=SLATE, va="center")

    ax1 = fig.add_axes([0.068, 0.155, 0.405, 0.500])
    clean_axes(ax1, "y")
    ax1.fill_between(years, ydt_p, yds_p, color=GRID, alpha=0.70, zorder=2)
    ax1.plot(years, yds_p, color=SLATE, linewidth=2.4, marker="o", markersize=5.0, zorder=4)
    ax1.plot(years, ydt_p, color=ACCENT, linewidth=2.4, marker="o", markersize=5.0, zorder=5)
    ax1.set_xlim(2017.6, 2026.5)
    ax1.set_ylim(145, 255)
    ax1.set_yticks([150, 200, 250])
    ax1.set_xticks([2018, 2020, 2022, 2024, 2026])
    ax1.set_title("Parça uzunluğu (kelime)", loc="left", fontsize=11.0, fontweight="bold", color=INK, pad=10)
    ax1.text(2022.0, 236, f"YDS ort. {fmt_tr(mean(yds_p), 1)}", ha="center", fontsize=9.8, fontweight="bold", color=SLATE)
    ax1.text(2022.0, 152, f"YDT ort. {fmt_tr(mean(ydt_p), 1)}", ha="center", fontsize=9.8, fontweight="bold", color=ACCENT)

    ax2 = fig.add_axes([0.552, 0.155, 0.405, 0.500])
    clean_axes(ax2, "y")
    ax2.plot(years, yds_q, color=SLATE, linewidth=2.4, marker="o", markersize=5.0, zorder=4)
    ax2.plot(years, ydt_q, color=ACCENT, linewidth=2.4, marker="o", markersize=5.0, zorder=5)
    ax2.set_xlim(2017.6, 2026.5)
    ax2.set_ylim(100, 170)
    ax2.set_yticks([100, 120, 140, 160])
    ax2.set_xticks([2018, 2020, 2022, 2024, 2026])
    ax2.set_title("Soru başına tam blok (kelime)", loc="left", fontsize=11.0, fontweight="bold", color=INK, pad=10)
    ax2.text(2024.0, 162, f"YDT ort. {fmt_tr(mean(ydt_q), 1)}", ha="center", fontsize=9.8, fontweight="bold", color=ACCENT)
    ax2.text(2021.3, 104, f"YDS ort. {fmt_tr(mean(yds_q), 1)}", ha="center", fontsize=9.8, fontweight="bold", color=SLATE)

    save_fig(fig, out_dir, "05-ydt-yds-okuma", "YDT ve YDS okuma parçası ve soru başına blok karşılaştırması (2018-2026)")


def build_all(repo_root: Path = DEFAULT_ROOT) -> list[str]:
    init_rc()
    data_dir = repo_root / "data"
    charts_dir = repo_root / "charts"
    charts_dir.mkdir(parents=True, exist_ok=True)

    chart_01_booklet_length(data_dir, charts_dir)
    chart_02_section_anatomy(data_dir, charts_dir)
    chart_03_reading_sets(data_dir, charts_dir)
    chart_04_translation_similarity(data_dir, charts_dir)
    chart_05_ydt_vs_yds(data_dir, charts_dir)
    return [
        "01-kitapcik-uzunlugu.png",
        "02-bolum-metin-yapisi.png",
        "03-okuma-setleri.png",
        "04-ceviri-benzerligi.png",
        "05-ydt-yds-okuma.png",
    ]


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_ROOT
    built = build_all(root)
    print(f"Rendered {len(built)} PNG + SVG figures -> {root / 'charts'}: {', '.join(built)}")
