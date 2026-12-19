
import unittest

from src.consensus import count_bases, call_consensus


class TestConsensus(unittest.TestCase):

    def setUp(self):
        self.reads = [
            {"start": 0, "sequence": "ATCG"},
            {"start": 0, "sequence": "ATCG"},
            {"start": 0, "sequence": "ATCG"},
            {"start": 0, "sequence": "AGCG"},
        ]

    def test_count_bases(self):
        result = count_bases(4, self.reads)

        self.assertEqual(result[0]["counts"]["A"], 4)
        self.assertEqual(result[1]["counts"]["T"], 3)
        self.assertEqual(result[1]["counts"]["G"], 1)
        self.assertEqual(result[0]["depth"], 4)

    def test_depth_calculation(self):
        result = count_bases(4, self.reads)

        for position in result:
            self.assertEqual(position["depth"], 4)

    def test_consensus_generation(self):
        result = call_consensus(
            4,
            self.reads,
            min_depth=3,
            min_confidence=0.6
        )

        self.assertEqual(result["consensus"], "ATCG")

    def test_tie_detection(self):
        reads = [
            {"start": 0, "sequence": "A"},
            {"start": 0, "sequence": "A"},
            {"start": 0, "sequence": "G"},
            {"start": 0, "sequence": "G"},
        ]

        result = call_consensus(1, reads)

        self.assertEqual(result["consensus"], "N")
        self.assertIn(0, result["ties"])

    def test_uncovered_position(self):
        reads = [
            {"start": 0, "sequence": "AT"}
        ]

        result = call_consensus(4, reads)

        self.assertEqual(result["consensus"], "ATNN")
        self.assertIn(2, result["uncovered_positions"])
        self.assertIn(3, result["uncovered_positions"])

    def test_low_confidence_detection(self):
        reads = [
            {"start": 0, "sequence": "A"},
            {"start": 0, "sequence": "A"},
            {"start": 0, "sequence": "G"},
            {"start": 0, "sequence": "T"},
        ]

        result = call_consensus(
            1,
            reads,
            min_depth=3,
            min_confidence=0.8
        )

        self.assertIn(0, result["low_confidence_positions"])

    def test_count_n_bases(self):
        reads = [
            {"start": 0, "sequence": "AN"},
            {"start": 0, "sequence": "AN"},
            {"start": 0, "sequence": "AT"},
        ]

        result = count_bases(2, reads)

        self.assertEqual(result[1]["counts"]["N"], 2)
        self.assertEqual(result[1]["depth"], 3)

    def test_invalid_reference_length(self):
        with self.assertRaises(ValueError):
            count_bases(0, [])

    def test_invalid_min_confidence(self):
        with self.assertRaises(ValueError):
            call_consensus(1, [], min_confidence=1.5)

    def test_invalid_min_depth(self):
        with self.assertRaises(ValueError):
            call_consensus(1, [], min_depth=0)


if __name__ == "__main__":
    unittest.main()
