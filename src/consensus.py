
from src.input_handler import validate_reads


DNA_BASES = ["A", "C", "G", "T", "N"]


def count_bases(reference_length, reads):
    """Count the support of each DNA base at every reference position."""

    if (
        isinstance(reference_length, bool)
        or not isinstance(reference_length, int)
        or reference_length <= 0
    ):
        raise ValueError("Reference length must be a positive integer.")

    validate_reads(reads, reference_length)

    position_counts = [
        {base: 0 for base in DNA_BASES}
        for _ in range(reference_length)
    ]

    for read in reads:
        start = read["start"]
        sequence = read["sequence"].upper()

        for offset, base in enumerate(sequence):
            position = start + offset
            position_counts[position][base] += 1

    results = []

    for position, counts in enumerate(position_counts):
        results.append({
            "position": position,
            "counts": counts,
            "depth": sum(counts.values())
        })

    return results


def call_consensus(reference_length, reads, min_depth=3, min_confidence=0.6):
    """Build a consensus sequence using majority voting."""

    if isinstance(min_depth, bool) or not isinstance(min_depth, int) or min_depth < 1:
        raise ValueError("Minimum depth must be a positive integer.")

    if (
        not isinstance(min_confidence, (int, float))
        or isinstance(min_confidence, bool)
        or not 0 <= min_confidence <= 1
    ):
        raise ValueError("Minimum confidence must be between 0 and 1.")

    counts_by_position = count_bases(reference_length, reads)

    consensus = []
    ties = []
    low_confidence_positions = []
    uncovered_positions = []
    position_details = []

    for item in counts_by_position:
        position = item["position"]
        counts = item["counts"]
        depth = item["depth"]

        if depth == 0:
            consensus_base = "N"
            confidence = 0.0
            is_tie = False
            uncovered_positions.append(position)

        else:
            highest_count = max(counts.values())

            winners = [
                base for base in DNA_BASES
                if counts[base] == highest_count
            ]

            is_tie = len(winners) > 1
            confidence = highest_count / depth

            if is_tie:
                consensus_base = "N"
                ties.append(position)
            else:
                consensus_base = winners[0]

        is_low_confidence = (
            depth < min_depth
            or confidence < min_confidence
            or consensus_base == "N"
        )

        if is_low_confidence:
            low_confidence_positions.append(position)

        consensus.append(consensus_base)

        position_details.append({
            **item,
            "consensus": consensus_base,
            "confidence": confidence,
            "tie": is_tie,
            "low_confidence": is_low_confidence
        })

    return {
        "consensus": "".join(consensus),
        "position_details": position_details,
        "ties": ties,
        "low_confidence_positions": low_confidence_positions,
        "uncovered_positions": uncovered_positions
    }
