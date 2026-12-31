"""Membuat ringkasan hasil analisis log."""
from collections import Counter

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
