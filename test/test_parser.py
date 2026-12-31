import unittest

from parser import parse_line # type: ignore


class TestParser(unittest.TestCase):
    def test_baris_valid(self):
        data = parse_line("2026-12-28 10:15:30 INFO Server berjalan")
        self.assertEqual(data["level"], "INFO")
        self.assertEqual(data["pesan"], "Server berjalan")

    def test_format_salah(self):
        self.assertIsNone(parse_line("format salah"))

    def test_tanggal_mustahil(self):
        self.assertIsNone(parse_line("2026-02-30 10:00:00 INFO tes"))


if __name__ == "__main__":
    unittest.main()