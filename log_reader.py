"""Membaca file log berformat .log atau .txt."""
import sys
from pathlib import Path

from parser import parse_line

EKSTENSI_VALID = {".log", ".txt"}


class LogReaderError(Exception):
    """Kesalahan saat membaca file log."""


def read_log(path):
    """Menghasilkan (nomor_baris, teks) untuk setiap baris yang tidak kosong."""
    file = Path(path)
    if not file.is_file():
        raise LogReaderError(f"File tidak ditemukan: {path}")
    if file.suffix.lower() not in EKSTENSI_VALID:
        raise LogReaderError(f"Format file tidak sesuai (harus .log atau .txt): {path}")

    try:
        with file.open(encoding="utf-8-sig") as f:
            for nomor, baris in enumerate(f, start=1):
                if baris.strip():
                    yield nomor, baris.strip()
    except UnicodeDecodeError:
        raise LogReaderError(f"File bukan teks UTF-8: {path}")
    except OSError as e:
        raise LogReaderError(f"File tidak dapat dibaca: {e}")


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else input("Path file log: ").strip()
    valid = tidak_valid = 0

    try:
        for nomor, baris in read_log(path):
            data = parse_line(baris)
            if data is None:
                tidak_valid += 1
                print(f"Baris {nomor}: format tidak sesuai -> {baris}")
            else:
                valid += 1
                print(f"Baris {nomor}: {data['tanggal']} | {data['waktu']} | "
                      f"{data['level']:<7} | {data['pesan']}")
    except LogReaderError as e:
        print(f"Error: {e}")
        return 1

    if valid + tidak_valid == 0:
        print("File log kosong.")
    else:
        print(f"\nSelesai: {valid} baris valid, {tidak_valid} baris tidak valid.")
    return 0


if __name__ == "__main__":
    sys.exit(main())