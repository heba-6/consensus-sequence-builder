
from src.input_handler import VALID_BASES


def edit_distance(sequence1, sequence2):
    """
    Calculate Levenshtein edit distance between two DNA sequences.

    Operations:
    - Substitution
    - Insertion
    - Deletion
    """

    previous_row = list(range(len(sequence2) + 1))

    for i, base1 in enumerate(sequence1, start=1):
        current_row = [i]

        for j, base2 in enumerate(sequence2, start=1):
            substitution_cost = 0 if base1 == base2 else 1

            current_row.append(
                min(
                    current_row[j - 1] + 1,
                    previous_row[j] + 1,
                    previous_row[j - 1] + substitution_cost
                )
            )

        previous_row = current_row

    return previous_row[-1]


def compare_sequences(reference, consensus):
    """
    Compare a consensus sequence against its known reference.

    N positions in the consensus are treated as unresolved,
    not as confirmed substitutions.

    Returns:
        Dictionary containing substitutions, unresolved positions,
        edit distance, and accuracy.
    """

    if not isinstance(reference, str) or not isinstance(consensus, str):
        raise ValueError("Both sequences must be strings.")

    reference = reference.upper()
    consensus = consensus.upper()

    if not reference or not consensus:
        raise ValueError("Sequences cannot be empty.")

    invalid_reference = set(reference) - VALID_BASES
    invalid_consensus = set(consensus) - VALID_BASES

    if invalid_reference:
        raise ValueError(
            f"Invalid reference symbols: {sorted(invalid_reference)}"
        )

    if invalid_consensus:
        raise ValueError(
            f"Invalid consensus symbols: {sorted(invalid_consensus)}"
        )

    substitutions = []
    unresolved_positions = []

    comparable_positions = 0

    for position, (ref_base, consensus_base) in enumerate(
        zip(reference, consensus)
    ):
        if ref_base == "N":
            continue

        if consensus_base == "N":
            unresolved_positions.append(position)
            continue

        comparable_positions += 1

        if ref_base != consensus_base:
            substitutions.append({
                "position": position,
                "reference": ref_base,
                "consensus": consensus_base
            })

    if comparable_positions > 0:
        accuracy = (
            (comparable_positions - len(substitutions))
            / comparable_positions
        ) * 100
    else:
        accuracy = None

    return {
        "substitution_count": len(substitutions),
        "substitutions": substitutions,
        "unresolved_positions": unresolved_positions,
        "edit_distance": edit_distance(reference, consensus),
        "accuracy": accuracy,
        "comparable_positions": comparable_positions,
        "length_difference": abs(len(reference) - len(consensus))
    }
