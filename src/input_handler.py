
from pathlib import Path
import json


VALID_BASES = {"A", "C", "G", "T", "N"}


def load_reference(file_path):
    """Load and validate a DNA reference sequence."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Reference file not found: {path}")

    sequence = path.read_text(encoding="utf-8").strip().upper()

    if not sequence:
        raise ValueError("Reference sequence cannot be empty.")

    invalid_bases = set(sequence) - VALID_BASES

    if invalid_bases:
        raise ValueError(
            f"Invalid DNA symbols in reference: {sorted(invalid_bases)}"
        )

    return sequence


def load_reads(file_path):
    """Load positioned DNA reads from a JSON file."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Reads file not found: {path}")

    try:
        with path.open("r", encoding="utf-8") as file:
            reads = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError("Invalid JSON format in reads file.") from error

    if not isinstance(reads, list):
        raise ValueError("Reads data must be a list.")

    return reads


def validate_reads(reads, reference_length):
    """Validate read coordinates and DNA symbols."""

    if (
        isinstance(reference_length, bool)
        or not isinstance(reference_length, int)
        or reference_length <= 0
    ):
        raise ValueError("Reference length must be a positive integer.")

    if not isinstance(reads, list):
        raise ValueError("Reads must be provided as a list.")

    for index, read in enumerate(reads):
        if not isinstance(read, dict):
            raise ValueError(f"Read {index} must be a dictionary.")

        if "start" not in read or "sequence" not in read:
            raise ValueError(
                f"Read {index} must contain 'start' and 'sequence'."
            )

        start = read["start"]
        sequence = read["sequence"]

        if isinstance(start, bool) or not isinstance(start, int):
            raise ValueError(f"Read {index}: start must be an integer.")

        if start < 0:
            raise ValueError(f"Read {index}: start cannot be negative.")

        if not isinstance(sequence, str) or not sequence:
            raise ValueError(
                f"Read {index}: sequence must be a non-empty string."
            )

        sequence = sequence.upper()

        invalid_bases = set(sequence) - VALID_BASES

        if invalid_bases:
            raise ValueError(
                f"Read {index}: invalid DNA symbols {sorted(invalid_bases)}."
            )

        if start + len(sequence) > reference_length:
            raise ValueError(
                f"Read {index}: read extends beyond the reference sequence."
            )

    return True
