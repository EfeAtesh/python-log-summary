import unittest

from main import summarize


class SummarizeTest(unittest.TestCase):
    def test_counts_levels_and_tracks_invalid_entries(self):
        counts, invalid = summarize(["INFO Started", "", "ERROR Failed", "WARN", "DEBUG Other"])

        self.assertEqual(counts, {"INFO": 1, "ERROR": 1})
        self.assertEqual(invalid, 2)


if __name__ == "__main__":
    unittest.main()
