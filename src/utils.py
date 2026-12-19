
import csv
from pathlib import Path


def save_text_report(content, file_path):
    """
    Save a text report to a file.
    """

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    path.write_text(content, encoding="utf-8")

    return path


def save_position_counts(position_details, file_path):
    """
    Save base counts and sequencing depth for every position as CSV.
    """

    path = Path(file_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "position",
        "A",
        "C",
        "G",
        "T",
        "N",
        "depth",
        "consensus",
        "confidence",
        "tie",
        "low_confidence"
    ]

    with path.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(
            csv_file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for item in position_details:
            counts = item["counts"]

            writer.writerow({
                "position": item["position"],
                "A": counts["A"],
                "C": counts["C"],
                "G": counts["G"],
                "T": counts["T"],
                "N": counts["N"],
                "depth": item["depth"],
                "consensus": item["consensus"],
                "confidence": item["confidence"],
                "tie": item["tie"],
                "low_confidence": item["low_confidence"]
            })

    return path
