"""Generate six mobile-friendly static figures for YDT Analiz.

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
ACCENT = "#a84328"
ACCENT_BAND = "#f6e5df"
SLATE = "#48605e"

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


WIDTH = 400
LEFT, RIGHT = 23, 377


class Plate:
    """Print layout in points. The same coordinates serve both export formats."""

    def __init__(self, height, section, title, subtitle):
        self.title = title
        self.fig = Figure(figsize=(WIDTH / 72, height / 72), facecolor=BG)
        self.ax = self.fig.add_axes((0, 0, 1, 1), xlim=(0, WIDTH), ylim=(height, 0))
        self.ax.axis("off")
        self.label(LEFT, 24, "EnglishAFL", 13, ACCENT, bold=True, serif=True)
        self.label(RIGHT, 24, section, 11, INK_MUTED, align="right", bold=True)
        self.bar(LEFT, 42, RIGHT - LEFT, 1, AXIS)
        self.label(LEFT, 68, title, 20, bold=True, serif=True)
        self.label(LEFT, 99, subtitle, 13, INK_MUTED)
        self.bar(LEFT, height - 41, RIGHT - LEFT, 1, AXIS)
        self.label(LEFT, height - 21, "englishafl.site", 11, INK_MUTED, bold=True)
        self.label(RIGHT, height - 21, "Kayra", 11, INK_MUTED, align="right")

    def label(self, x, y, text, size=14, color=INK, *, align="left", bold=False, serif=False):
        self.ax.text(x, y, text, va="center", ha=align, color=color, fontsize=size,
                     fontweight="bold" if bold else "normal",
                     fontfamily="serif" if serif else "sans-serif")

    def bar(self, x, y, width, height, color):
        self.ax.add_patch(Rectangle((x, y - height / 2), width, height, fc=color, lw=0))

    def save(self, out_dir, stem):
        self.fig.savefig(out_dir / f"{stem}.png", dpi=220, facecolor=BG)
        svg = out_dir / f"{stem}.svg"
        self.fig.savefig(svg, facecolor=BG, metadata={"Date": None, "Title": self.title})
        # Matplotlib emits trailing spaces at line breaks inside path data.
        lines = svg.read_text(encoding="utf8").splitlines()
        svg.write_text("\n".join(line.rstrip() for line in lines) + "\n", encoding="utf8", newline="\n")


def chart_01_booklet_length(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "yillik_kelime_sayilari.csv")

    def period(*keys):
        counts = [sum(int(row[k]) for k in keys) for row in rows]
        return mean(counts[:6]), mean(counts[6:])

    early, late = period("toplam_unicode")
    parts = [
        ("Seçenekler", period("tum_secenekler"), ACCENT),
        ("Soru kökleri", period("soru_kokleri"), "#806434"),
        ("Okuma ve cloze parçaları", period("okuma_parcalari", "cloze"), SLATE),
    ]
    total = late - early
    p = Plate(482, "İNGİLİZCE YDT   /   2018–2026", "YDT kitapçığı ne kadar uzadı?",
              "Sınav başına ortalama İngilizce kelime sayısı")
    for x, label, value in [(100, "2018–2023", early), (300, "2024–2026", late)]:
        p.label(x, 140, label, 13, INK_MUTED, align="center")
        p.label(x, 169, fmt_tr(value), 27, serif=True, bold=True, align="center")
    p.label(200, 166, "→", 22, INK_MUTED, align="center")
    p.bar(LEFT, 202, RIGHT - LEFT, 1, GRID)
    p.label(LEFT, 228, f"{fmt_tr(total)} kelimelik artışın dağılımı", 16, bold=True)
    for i, (name, (a, b), color) in enumerate(parts):
        y = 268 + i * 57
        p.label(LEFT, y, name, 13, bold=True)
        p.label(299, y, "+" + fmt_tr(b - a, 1), 13, align="right")
        p.label(RIGHT, y, "%" + fmt_tr(100 * (b - a) / total, 1), 13, align="right", color=color, bold=True)
        p.bar(LEFT, y + 18, RIGHT - LEFT, 8, GRID)
        p.bar(LEFT, y + 18, (RIGHT - LEFT) * (b - a) / total, 8, color)
    p.label(LEFT, 425, "Yuvarlama nedeniyle yüzdelerin toplamı %100’ü aşabilir.", 11, INK_MUTED)
    p.save(out_dir, "01-kitapcik-uzunlugu")


def chart_02_section_anatomy(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "bolum_metin_yapisi.csv")
    p = Plate(650, "İNGİLİZCE YDT   /   2018–2026", "Bir soruda kaç kelime var?",
              "Soru kökü, seçenekler ve varsa parçanın payı")
    values = {r["grup_kodu"]: float(r["soru_basi_toplam"]) for r in rows}
    names = {"irrelevant_sentence": "Anlam bütünlüğünü bozan cümle",
             "translation_en_tr": "İngilizceden Türkçeye", "translation_tr_en": "Türkçeden İngilizceye"}
    ordered = sorted(rows, key=lambda r: -values[r["grup_kodu"]])
    main = [r for r in ordered if not r["grup_kodu"].startswith("translation")]
    translations = [r for r in ordered if r not in main]
    for i, row in enumerate(main + translations):
        key = row["grup_kodu"]
        y = 136 + 37 * i + (43 if i >= len(main) else 0)
        color = ACCENT if key == "reading_comprehension" else SLATE
        p.label(LEFT, y, names.get(key, row["bolum_tr"]), 13.5, bold=key == "reading_comprehension")
        p.label(RIGHT, y, fmt_tr(values[key], 1), 14, color, align="right", bold=True)
        p.bar(LEFT, y + 14, 300 * values[key] / max(values.values()), 6, color)
    p.label(LEFT, 477, "Çeviride yalnızca İngilizce kısımlar", 13, INK_MUTED, bold=True)
    p.label(LEFT, 590, "Ortak metni soru sayısına böldüm.", 12, INK_MUTED)
    p.save(out_dir, "02-bolum-metin-yapisi")


def chart_03_reading_sets(data_dir: Path, out_dir: Path):
    rows = {(r["yil"], r["sorular"]): r for r in load_csv(data_dir, "okuma_parcalari_45.csv")}
    pair = [rows["2019", "38-40"], rows["2018", "41-43"]]
    first, second = (int(r["toplam_set_kelime"]) for r in pair)
    words = int(pair[0]["parca_kelime"])
    if words != int(pair[1]["parca_kelime"]):
        raise ValueError("Selected passages must have equal word counts")
    p = Plate(467, "İNGİLİZCE YDT   /   OKUMA", f"İki okuma parçası da {words} kelime",
              f"Üç soru ve şıkları eklenince fark {second - first} kelime.")
    fields = ["parca_kelime", "uc_kok_kelime", "onbes_secenek_kelime"]
    colors = [SLATE, "#a68653", ACCENT]
    for i, (row, title) in enumerate(zip(pair, ("Freud ve rüyalar", "Amazon’da ormansızlaşma"))):
        y = 146 + 86 * i
        p.label(LEFT, y, title, 14, bold=True)
        p.label(RIGHT, y, row["yil"] + ", " + row["sorular"].replace("-", "–"), 12, INK_MUTED, align="right")
        x = LEFT
        for field, color in zip(fields, colors):
            width = 296 * int(row[field]) / max(first, second)
            p.bar(x, y + 31, width, 23, color)
            x += width
        p.label(x + 9, y + 31, row["toplam_set_kelime"], 15, bold=True)
    for x, title in [(212, "2019"), (287, "2018"), (RIGHT, "Fark")]:
        p.label(x, 310, title, 12, INK_MUTED, align="right", bold=True)
    p.bar(LEFT, 324, RIGHT - LEFT, 1, GRID)
    for i, (field, title, color) in enumerate(zip(fields, ["Parça", "3 soru kökü", "15 seçenek"], colors)):
        a, b = (int(r[field]) for r in pair)
        y = 343 + 29 * i
        p.bar(LEFT, y, 10, 10, color)
        p.label(43, y, title)
        for x, value in [(212, str(a)), (287, str(b)), (RIGHT, f"{b-a:+d}" if a != b else "0")]:
            p.label(x, y, value, align="right", bold=x == RIGHT)
    p.save(out_dir, "03-okuma-setleri")


def chart_04_translation_similarity(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "ceviri_ve_kisayollar.csv")
    p = Plate(498, "İNGİLİZCE YDT   /   2018–2026", "Çeviri şıklarında ortak kelimeler",
              "İki şıkta geçen kelimelerin yüzde kaçı ortak?")
    p.label(132, 139, "Türkçe", 13, SLATE, align="right", bold=True)
    p.label(RIGHT, 139, "İngilizce", 13, ACCENT, align="right", bold=True)
    for i, row in enumerate(rows):
        y = 169 + 30 * i
        if row["yil"] == "2024":
            p.bar(15, y, 370, 28, ACCENT_BAND)
        p.label(LEFT, y, row["yil"], 13, bold=True)
        a, b = (float(row[k + "_jaccard_pct"]) for k in ("en_tr", "tr_en"))
        p.label(132, y, "%" + fmt_tr(a, 1), 14, SLATE, align="right", bold=True)
        p.label(RIGHT, y, "%" + fmt_tr(b, 1), 14, ACCENT, align="right", bold=True)
        # A shared 0–100% scale for the two answer languages.
        for j, (value, color) in enumerate(((a, SLATE), (b, ACCENT))):
            p.bar(149, y - 5 + j * 10, 150 * value / 100, 7, color)
    p.label(LEFT, 437, "108 soruda 1.080 seçenek çifti, yıllık ortalamalar", 11.5, INK_MUTED)
    p.save(out_dir, "04-ceviri-benzerligi")


def chart_05_ydt_vs_yds(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "ydt_yds_karsilastirma.csv")
    p = Plate(500, "İNGİLİZCE   /   2018–2026", "YDT ve YDS’de okuma soruları",
              "2018–2026 ortalaması, İngilizce kelime sayısı")
    for y, field, label, note in [
        (143, "parca_ort", "Bir okuma parçası", "YDT’de 45, YDS’de 95 parça"),
        (303, "soru_basi", "Soru başına düşen kelime sayısı", "Parça ve soruların toplamı, soru sayısına bölündü."),
    ]:
        p.label(LEFT, y, label, 16, bold=True)
        p.label(LEFT, y + 23, note, 12.5, INK_MUTED)
        for j, (exam, color) in enumerate([("ydt", ACCENT), ("yds", SLATE)]):
            value = mean(float(row[exam + "_" + field]) for row in rows)
            mid = y + 53 + j * 32
            p.label(LEFT, mid, exam.upper(), 14, color, bold=True)
            width = value * 1.04
            p.bar(73, mid, width, 16, color)
            p.label(82 + width, mid, fmt_tr(value, 1), 15, bold=True)
    p.bar(LEFT, 265, RIGHT - LEFT, 1, GRID)
    p.label(LEFT, 422, "YDT’de her parçaya 3, YDS’de 4 soru düşüyor.", 13)
    p.label(LEFT, 443, "Toplam 135 YDT ve 380 YDS okuma sorusu.", 12, INK_MUTED)
    p.save(out_dir, "05-ydt-yds-okuma")


def chart_06_frequency(data_dir: Path, out_dir: Path):
    rows = load_csv(data_dir, "kelime_sikligi.csv")
    counts = [sum(int(row[key]) for row in rows) for key in ("en_sik", "arada", "en_seyrek")]
    total = sum(counts)
    p = Plate(326, "İNGİLİZCE YDT   /   2018–2026", "Doğru cevap ne kadar yaygın?",
              "Genel İngilizcede kullanım sıklığına göre")
    p.label(LEFT, 119, f"her sorunun beş seçeneğini karşılaştırdım ({total} soru).", 13, INK_MUTED)
    for i, (name, n) in enumerate(zip(["En sık", "Arada", "En seyrek"], counts)):
        mid = 158 + 38 * i
        width = 218 * n / max(counts)
        p.label(LEFT, mid, name, 14, bold=True)
        p.bar(105, mid, width, 19, SLATE if i == 1 else ACCENT)
        p.label(114 + width, mid, str(n), 15, bold=True)
    p.label(LEFT, 266, "İlk dört soru. Eksik verisi olan sorular hariç.", 12, INK_MUTED)
    p.save(out_dir, "06-kelime-sikligi")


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
    chart_06_frequency(data_dir, charts_dir)
    return [
        "01-kitapcik-uzunlugu.png",
        "02-bolum-metin-yapisi.png",
        "03-okuma-setleri.png",
        "04-ceviri-benzerligi.png",
        "05-ydt-yds-okuma.png",
        "06-kelime-sikligi.png",
    ]


if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_ROOT
    built = build_all(root)
    print(f"Rendered {len(built)} PNG + SVG figures -> {root / 'charts'}: {', '.join(built)}")
