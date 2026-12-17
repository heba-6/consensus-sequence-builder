
import json
import tempfile
import unittest
from pathlib import Path

from src.input_handler import (
    load_reference,
    load_reads,
    validate_reads,
)


class TestInputHandler(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_dir = Path(self.temp_dir.name)

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_load_valid_reference(self):
        reference_file = self.test_dir / "reference.txt"
        reference_file.write_text("ATCGATCG", encoding="utf-8")

        result = load_reference(reference_file)

        self.assertEqual(result, "ATCGATCG")

    def test_load_reference_with_lowercase(self):
        reference_file = self.test_dir / "reference.txt"
        reference_file.write_text("atcgatcg", encoding="utf-8")

        result = load_reference(reference_file)

        self.assertEqual(result, "ATCGATCG")

    def test_load_reference_with_invalid_symbol(self):
        reference_file = self.test_dir / "reference.txt"
        reference_file.write_text("ATCX", encoding="utf-8")

        with self.assertRaises(ValueError):
            load_reference(reference_file)

    def test_load_missing_reference(self):
        reference_file = self.test_dir / "missing.txt"

        with self.assertRaises(FileNotFoundError):
            load_reference(reference_file)

    def test_load_valid_reads(self):
        reads_file = self.test_dir / "reads.json"

        reads = [
            {"start": 0, "sequence": "ATCG"},
            {"start": 2, "sequence": "CGAT"},
        ]

        reads_file.write_text(json.dumps(reads), encoding="utf-8")

        result = load_reads(reads_file)

        self.assertEqual(result, reads)

    def test_load_missing_reads(self):
        reads_file = self.test_dir / "missing.json"

        with self.assertRaises(FileNotFoundError):
            load_reads(reads_file)

    def test_load_invalid_json(self):
        reads_file = self.test_dir / "reads.json"
        reads_file.write_text("[invalid json", encoding="utf-8")

        with self.assertRaises(ValueError):
            load_reads(reads_file)

    def test_load_reads_not_a_list(self):
        reads_file = self.test_dir / "reads.json"
        reads_file.write_text('{"start": 0}', encoding="utf-8")

        with self.assertRaises(ValueError):
            load_reads(reads_file)

    def test_validate_valid_reads(self):
        reads = [
            {"start": 0, "sequence": "ATCG"},
            {"start": 2, "sequence": "CGAT"},
        ]

        self.assertTrue(validate_reads(reads, 8))

    def test_validate_negative_position(self):
        reads = [
            {"start": -1, "sequence": "ATCG"}
        ]

        with self.assertRaises(ValueError):
            validate_reads(reads, 8)

    def test_validate_invalid_symbol(self):
        reads = [
            {"start": 0, "sequence": "ATCX"}
        ]

        with self.assertRaises(ValueError):
            validate_reads(reads, 8)

    def test_validate_read_outside_reference(self):
        reads = [
            {"start": 6, "sequence": "ATCG"}
        ]

        with self.assertRaises(ValueError):
            validate_reads(reads, 8)

    def test_validate_boolean_start_position(self):
        reads = [
            {"start": True, "sequence": "ATCG"}
        ]

        with self.assertRaises(ValueError):
            validate_reads(reads, 12)

    def test_validate_missing_read_field(self):
        reads = [
            {"start": 0}
        ]

        with self.assertRaises(ValueError):
            validate_reads(reads, 12)

    def test_validate_empty_read_sequence(self):
        reads = [
            {"start": 0, "sequence": ""}
        ]

        with self.assertRaises(ValueError):
            validate_reads(reads, 12)

    def test_validate_read_with_invalid_type(self):
        reads = [
            {"start": 0, "sequence": 123}
        ]

        with self.assertRaises(ValueError):
            validate_reads(reads, 12)

    def test_validate_zero_reference_length(self):
        with self.assertRaises(ValueError):
            validate_reads([], 0)


if __name__ == "__main__":
    unittest.main()
