import tempfile
import unittest
from pathlib import Path

from history import HistoryError, load_history, save_history # type: ignore
from report import build_summary, export_csv, export_txt # type: ignore

LOGS = [
    {
        "tanggal": "2026-12-28",
        "waktu": "10:00:00",
        "level": "ERROR",
        "pesan": "Unauthorized access detected",
    }
]


class TestReportDanHistory(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)
        self.ringkasan = build_summary(LOGS, "uji.log")

    def test_ringkasan(self):
        self.assertEqual(self.ringkasan["total"], 1)
        self.assertEqual(self.ringkasan["error"], 1)
        self.assertEqual(len(self.ringkasan["ancaman"]), 1)

    def test_ekspor(self):
        csv_file = export_csv(self.ringkasan, self.folder / "a.csv")
        txt_file = export_txt(self.ringkasan, self.folder / "a.txt")
        self.assertIn("total,1", csv_file.read_text(encoding="utf-8"))
        self.assertIn("Unauthorized", txt_file.read_text(encoding="utf-8"))

    def test_riwayat_bertambah(self):
        path = self.folder / "h.json"
        save_history(self.ringkasan, path)
        save_history(self.ringkasan, path)
        self.assertEqual(len(load_history(path)), 2)

    def test_riwayat_rusak(self):
        path = self.folder / "h.json"
        path.write_text("bukan json", encoding="utf-8")
        with self.assertRaises(HistoryError):
            load_history(path)


if __name__ == "__main__":
    unittest.main()