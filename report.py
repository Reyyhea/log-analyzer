"""Membuat ringkasan hasil analisis log."""
import csv
from collections import Counter
from pathlib import Path

from analyzer import count_by_level, count_logs
from detector import analyze_risk

GARIS = "=" * 36


def build_summary(logs, sumber, jumlah_tidak_valid=0):
    """Mengumpulkan hasil analisis ke dalam satu dictionary."""
    per_level = count_by_level(logs)
    return {
        "file": str(sumber),
        "total": count_logs(logs),
        "info": per_level["INFO"],
        "warning": per_level["WARNING"],
        "error": per_level["ERROR"],
        "tidak_valid": jumlah_tidak_valid,
        "ancaman": analyze_risk(logs),
    }


def format_summary(ringkasan):
    """Mengubah dictionary ringkasan menjadi teks dashboard."""
    baris = [
        GARIS,
        "PYTHON LOG ANALYZER".center(36),
        GARIS,
        f"File: {ringkasan['file']}",
        "",
        f"{'TOTAL LOG':<17}: {ringkasan['total']}",
        f"{'INFO':<17}: {ringkasan['info']}",
        f"{'WARNING':<17}: {ringkasan['warning']}",
        f"{'ERROR':<17}: {ringkasan['error']}",
        f"{'BARIS TIDAK VALID':<17}: {ringkasan['tidak_valid']}",
        f"{'AKTIVITAS CURIGA':<17}: {len(ringkasan['ancaman'])}",
        "",
        "SUSPICIOUS ACTIVITY:",
    ]

    jumlah = Counter(a["activity"] for a in ringkasan["ancaman"])
    if jumlah:
        baris += [f"[!] {nama} ({n}x)" for nama, n in jumlah.items()]
    else:
        baris.append("Tidak ada aktivitas mencurigakan.")

    baris.append(GARIS)
    return "\n".join(baris)


def export_txt(ringkasan, path="reports/report.txt"):
    """Menyimpan tampilan dashboard ke file TXT."""
    tujuan = Path(path)
    tujuan.parent.mkdir(parents=True, exist_ok=True)
    tujuan.write_text(format_summary(ringkasan) + "\n", encoding="utf-8")
    return tujuan


def export_csv(ringkasan, path="reports/report.csv"):
    """Menyimpan ringkasan dan daftar aktivitas mencurigakan ke file CSV."""
    tujuan = Path(path)
    tujuan.parent.mkdir(parents=True, exist_ok=True)

    with tujuan.open("w", newline="", encoding="utf-8") as f:
        penulis = csv.writer(f)
        penulis.writerow(["metrik", "nilai"])
        for kunci in ("file", "total", "info", "warning", "error", "tidak_valid"):
            penulis.writerow([kunci, ringkasan[kunci]])

        penulis.writerow([])
        kolom = ["activity", "risk_level", "ip", "attempts", "time", "message"]
        tabel = csv.DictWriter(f, fieldnames=kolom)
        tabel.writeheader()
        tabel.writerows(ringkasan["ancaman"])

    return tujuan