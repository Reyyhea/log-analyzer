import unittest

from analyzer import count_by_level, filter_by_level, search_keyword # type: ignore

LOGS = [
    {"level": "INFO", "pesan": "User admin logged in"},
    {"level": "ERROR", "pesan": "Database connection failed"},
]


class TestAnalyzer(unittest.TestCase):
    def test_hitung_per_level(self):
        self.assertEqual(count_by_level(LOGS), {"INFO": 1, "WARNING": 0, "ERROR": 1})

    def test_filter_level(self):
        self.assertEqual(filter_by_level(LOGS, "error"), [LOGS[1]])

    def test_cari_kata_kunci(self):
        self.assertEqual(search_keyword(LOGS, "DATABASE"), [LOGS[1]])


if __name__ == "__main__":
    unittest.main()