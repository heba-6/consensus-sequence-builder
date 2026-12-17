
import unittest

from src.evaluation import edit_distance, compare_sequences


class TestEvaluation(unittest.TestCase):

    def test_identical_sequences(self):
        result = compare_sequences("ATCG", "ATCG")

        self.assertEqual(result["substitution_count"], 0)
        self.assertEqual(result["edit_distance"], 0)
        self.assertEqual(result["accuracy"], 100.0)

    def test_single_substitution(self):
        result = compare_sequences("ATCG", "ATGG")

        self.assertEqual(result["substitution_count"], 1)
        self.assertEqual(result["edit_distance"], 1)
        self.assertEqual(result["substitutions"][0]["position"], 2)

    def test_unresolved_position(self):
        result = compare_sequences("ATCG", "ATNG")

        self.assertEqual(result["substitution_count"], 0)
        self.assertEqual(result["unresolved_positions"], [2])
        self.assertEqual(result["edit_distance"], 1)

    def test_accuracy_calculation(self):
        result = compare_sequences("ATCG", "ATGG")

        self.assertAlmostEqual(result["accuracy"], 75.0)

    def test_edit_distance_insertion(self):
        self.assertEqual(edit_distance("ATCG", "ATTCG"), 1)

    def test_edit_distance_deletion(self):
        self.assertEqual(edit_distance("ATTCG", "ATCG"), 1)

    def test_invalid_reference(self):
        with self.assertRaises(ValueError):
            compare_sequences("ATCX", "ATCG")

    def test_invalid_consensus(self):
        with self.assertRaises(ValueError):
            compare_sequences("ATCG", "ATCU")

    def test_different_sequence_lengths(self):
        result = compare_sequences("ATCG", "ATC")

        self.assertEqual(result["length_difference"], 1)
        self.assertEqual(result["edit_distance"], 1)
        self.assertEqual(result["comparable_positions"], 3)

    def test_no_comparable_positions(self):
        result = compare_sequences("AT", "NN")

        self.assertIsNone(result["accuracy"])
        self.assertEqual(result["comparable_positions"], 0)
        self.assertEqual(result["unresolved_positions"], [0, 1])


if __name__ == "__main__":
    unittest.main()
