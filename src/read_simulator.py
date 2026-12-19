
import random

from src.input_handler import VALID_BASES


DNA_BASES = ["A", "C", "G", "T"]


def generate_reads(
    reference,
    coverage=10,
    read_length=5,
    error_rate=0.01,
    seed=42
):
    """Generate positioned DNA reads with substitution errors."""

    if not isinstance(reference, str) or not reference:
        raise ValueError("Reference must be a non-empty string.")

    reference = reference.upper()

    if set(reference) - VALID_BASES:
        raise ValueError("Reference contains invalid DNA symbols.")

    if isinstance(coverage, bool) or not isinstance(coverage, int) or coverage <= 0:
        raise ValueError("Coverage must be a positive integer.")

    if isinstance(read_length, bool) or not isinstance(read_length, int) or read_length <= 0:
        raise ValueError("Read length must be a positive integer.")

    if read_length > len(reference):
        raise ValueError("Read length cannot exceed reference length.")

    if (
        not isinstance(error_rate, (int, float))
        or isinstance(error_rate, bool)
        or not 0 <= error_rate <= 1
    ):
        raise ValueError("Error rate must be between 0 and 1.")

    rng = random.Random(seed)

    reference_length = len(reference)

    number_of_reads = max(
        1,
        round(coverage * reference_length / read_length)
    )

    # Generate all read positions first.
    starts = [
        rng.randint(0, reference_length - read_length)
        for _ in range(number_of_reads)
    ]

    reads = []

    for start in starts:
        original_read = reference[start:start + read_length]
        noisy_read = []

        for base in original_read:
            if rng.random() < error_rate:
                alternatives = [
                    candidate for candidate in DNA_BASES
                    if candidate != base
                ]
                noisy_read.append(rng.choice(alternatives))
            else:
                noisy_read.append(base)

        reads.append({
            "start": start,
            "sequence": "".join(noisy_read)
        })

    return reads
