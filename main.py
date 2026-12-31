"""Titik masuk aplikasi Log Analyzer."""
from analyzer import filter_by_date, filter_by_level, search_keyword
from history import HistoryError, format_history, load_history, save_history # type: ignore
from log_reader import LogReaderError, read_log
from parser import parse_line # type: ignore
from report import build_summary, export_csv, export_txt, format_summary # type: ignore

MENU = """
=== PYTHON LOG ANALYZER ===
1. Analisis file log
2. Cari / filter log
3. Lihat riwayat analisis
0. Keluar"""

FILTER = {"1": filter_by_date, "2": filter_by_level, "3": search_keyword}


def load_logs(path):
    """Mengembalikan (log_valid, jumlah_baris_tidak_valid)."""
    hasil = [parse_line(teks) for _, teks in read_log(path)]
    logs = [data for data in hasil if data is not None]
    return logs, len(hasil) - len(logs)


def analyze(path):
    logs, tidak_valid = load_logs(path)
    ringkasan = build_summary(logs, path, tidak_valid)
    print(format_summary(ringkasan))
    print(f"Report saved: {export_csv(ringkasan)}")
    print(f"Report saved: {export_txt(ringkasan)}")
    save_history(ringkasan)


def search(path):
    logs, _ = load_logs(path)
    pilihan = input("Filter 1) tanggal  2) level  3) kata kunci: ").strip()
    if pilihan not in FILTER:
        print("Pilihan filter tidak tersedia.")
        return

    nilai = input("Nilai yang dicari: ").strip()
    hasil = FILTER[pilihan](logs, nilai)
    for log in hasil:
        print(f"{log['tanggal']} {log['waktu']} {log['level']:<7} {log['pesan']}")
    print(f"{len(hasil)} log ditemukan.")


def main():
    aksi = {"1": analyze, "2": search}
    while True:
        print(MENU)
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            break

        try:
            if pilihan in aksi:
                aksi[pilihan](input("Path file log: ").strip())
            elif pilihan == "3":
                print(format_history(load_history()))
            else:
                print("Menu tidak tersedia.")
        except (LogReaderError, HistoryError, OSError) as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()
