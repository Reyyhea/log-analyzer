"""Menyimpan dan menampilkan riwayat analisis log."""
import json
from datetime import datetime
from pathlib import Path

FILE_RIWAYAT = "reports/history.json"


class HistoryError(Exception):
    """File riwayat tidak dapat dibaca."""


def load_history(path=FILE_RIWAYAT):
    """Mengembalikan list riwayat, atau list kosong jika belum ada."""
    file = Path(path)
    if not file.exists():
        return []
    try:
        data = json.loads(file.read_text(encoding="utf-8"))
    except ValueError:
        raise HistoryError(f"File riwayat rusak: {path}")
    if not isinstance(data, list):
        raise HistoryError(f"Isi file riwayat tidak sesuai: {path}")
    return data


def save_history(ringkasan, path=FILE_RIWAYAT):
    """Menambahkan satu hasil analisis ke file riwayat."""
    riwayat = load_history(path)
    catatan = {
        "waktu_analisis": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "file": ringkasan["file"],
        "total": ringkasan["total"],
        "info": ringkasan["info"],
        "warning": ringkasan["warning"],
        "error": ringkasan["error"],
        "aktivitas_curiga": len(ringkasan["ancaman"]),
    }
    riwayat.append(catatan)

    file = Path(path)
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(json.dumps(riwayat, indent=2), encoding="utf-8")
    return catatan


def format_history(riwayat):
    """Mengubah list riwayat menjadi teks."""
    if not riwayat:
        return "Belum ada riwayat analisis."
    return "\n".join(
        f"{nomor}. {c['waktu_analisis']} | {c['file']} | total={c['total']} "
        f"error={c['error']} curiga={c['aktivitas_curiga']}"
        for nomor, c in enumerate(riwayat, start=1)
    )