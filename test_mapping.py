import unittest
from mapping_filtering import run_mapping


class TestDataMapping(unittest.TestCase):

    def test_total_records(self):
        print("Running: test_total_records")
        result = run_mapping()
        self.assertEqual(result["total_raw_records"], 100)

    def test_unique_lookup_values(self):
        print("Running: test_unique_lookup_values")
        result = run_mapping()
        self.assertEqual(result["unique_lookup_values"], 100)

    def test_no_duplicates(self):
        print("Running: test_no_duplicates")
        result = run_mapping()
        self.assertEqual(result["duplicate_removed"], 0)

    def test_all_rows_matched(self):
        print("Running: test_all_rows_matched")
        result = run_mapping()
        self.assertEqual(result["matched_rows"], 100)

    def test_no_unmatched_values(self):
        print("Running: test_no_unmatched_values")
        result = run_mapping()
        self.assertEqual(result["unmatched_values"], 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)