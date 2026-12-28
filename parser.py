"""Parsing dan validasi satu baris log.

Format: YYYY-MM-DD HH:MM:SS LEVEL pesan
Contoh: 2026-12-28 10:15:30 INFO Server berjalan
"""
import re
from datetime import datetime

POLA_LOG = re.compile(
    r"(?P<tanggal>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<waktu>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>INFO|WARNING|ERROR)\s+"
    r"(?P<pesan>.+)"
)


def parse_line(baris):
    """Mengembalikan dict hasil parsing, atau None jika format tidak valid."""
    cocok = POLA_LOG.fullmatch(baris.strip())
    if not cocok:
        return None

    data = cocok.groupdict()
    try:
        # Menolak tanggal/waktu mustahil, misalnya 2026-02-30 atau 25:00:00
        datetime.strptime(f"{data['tanggal']} {data['waktu']}", "%Y-%m-%d %H:%M:%S")
    except ValueError:
        return None
    return data