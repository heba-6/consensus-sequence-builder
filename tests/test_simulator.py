
import unittest

from src.read_simulator import generate_reads


class TestReadSimulator(unittest.TestCase):

    def setUp(self):
        self.reference = "ATCGATCGATCGATCG"

    def test_generate_reads(self):
        reads = generate_reads(
            self.reference,
            coverage=5,
            read_length=4,
            error_rate=0,
            seed=42,
        )

        self.assertTrue(len(reads) > 0)

        for read in reads:
            self.assertIn("start", read)
            self.assertIn("sequence", read)
            self.assertEqual(len(read["sequence"]), 4)

    def test_reproducibility(self):
        reads_1 = generate_reads(
            self.reference, 5, 4, 0.1, 42
        )

        reads_2 = generate_reads(
            self.reference, 5, 4, 0.1, 42
        )

        self.assertEqual(reads_1, reads_2)

    def test_different_seeds(self):
        reads_1 = generate_reads(
            self.reference, 5, 4, 0.5, 42
        )

        reads_2 = generate_reads(
            self.reference, 5, 4, 0.5, 99
        )

        self.assertNotEqual(reads_1, reads_2)

    def test_no_errors_when_error_rate_is_zero(self):
        reads = generate_reads(
            self.reference, 5, 4, 0, 42
        )

        for read in reads:
            start = read["start"]
            expected = self.reference[start:start + 4]

            self.assertEqual(read["sequence"], expected)

    def test_average_coverage(self):
        reads = generate_reads(
            self.reference,
            coverage=5,
            read_length=4,
            error_rate=0,
            seed=42,
        )

        depths = [0] * len(self.reference)

        for read in reads:
            start = read["start"]

            for offset in range(len(read["sequence"])):
                depths[start + offset] += 1

        average_depth = sum(depths) / len(depths)

        self.assertAlmostEqual(average_depth, 5.0)

    def test_invalid_reference(self):
        with self.assertRaises(ValueError):
            generate_reads("ATCX", coverage=5)

    def test_invalid_error_rate(self):
        with self.assertRaises(ValueError):
            generate_reads(self.reference, error_rate=1.5)

    def test_invalid_coverage(self):
        with self.assertRaises(ValueError):
            generate_reads(self.reference, coverage=0)

    def test_invalid_read_length(self):
        with self.assertRaises(ValueError):
            generate_reads(self.reference, read_length=0)

    def test_read_length_larger_than_reference(self):
        with self.assertRaises(ValueError):
            generate_reads(self.reference, read_length=100)


if __name__ == "__main__":
    unittest.main()
