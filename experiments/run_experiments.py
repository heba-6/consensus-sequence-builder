
import csv
from pathlib import Path
from statistics import mean

from src.input_handler import load_reference
from src.read_simulator import generate_reads
from src.consensus import call_consensus
from src.evaluation import compare_sequences


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

REFERENCE_PATH = PROJECT_ROOT / "data" / "reference" / "experiment_reference.txt"
RESULTS_PATH = PROJECT_ROOT / "results" / "experiment_results.csv"


# Experiment settings
COVERAGE_LEVELS = [2, 5, 10, 20]
ERROR_RATES = [0.0, 0.01, 0.05, 0.10, 0.20]

REPLICATES = 20
READ_LENGTH = 50

MIN_DEPTH = 3
MIN_CONFIDENCE = 0.60


def run_single_experiment(reference, coverage, error_rate, seed):
    """
    Run one simulation and evaluate its consensus result.
    """

    read_length = min(READ_LENGTH, len(reference))

    reads = generate_reads(
        reference=reference,
        coverage=coverage,
        read_length=read_length,
        error_rate=error_rate,
        seed=seed
    )

    consensus_result = call_consensus(
        reference_length=len(reference),
        reads=reads,
        min_depth=MIN_DEPTH,
        min_confidence=MIN_CONFIDENCE
    )

    evaluation = compare_sequences(
        reference,
        consensus_result["consensus"]
    )

    depths = [
        item["depth"]
        for item in consensus_result["position_details"]
    ]

    covered_positions = sum(
        1 for depth in depths if depth > 0
    )

    coverage_breadth = (
        covered_positions / len(reference)
    ) * 100

    return {
        "accuracy": evaluation["accuracy"],
        "substitutions": evaluation["substitution_count"],
        "edit_distance": evaluation["edit_distance"],
        "average_depth": mean(depths),
        "coverage_breadth": coverage_breadth,
        "minimum_depth": min(depths),
        "maximum_depth": max(depths),
        "low_confidence_positions": len(
            consensus_result["low_confidence_positions"]
        ),
        "ties": len(consensus_result["ties"]),
        "uncovered_positions": len(
            consensus_result["uncovered_positions"]
        )
    }


def run_all_experiments():
    """
    Run experiments across coverage and error-rate conditions.
    Save aggregated results as a CSV file.
    """

    reference = load_reference(REFERENCE_PATH)

    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)

    rows = []

    print("\nStarting Consensus Sequence Experiments")
    print("=" * 75)

    for coverage in COVERAGE_LEVELS:
        for error_rate in ERROR_RATES:

            replicate_results = []

            for replicate in range(REPLICATES):
                seed = 42 + replicate

                result = run_single_experiment(
                    reference=reference,
                    coverage=coverage,
                    error_rate=error_rate,
                    seed=seed
                )

                replicate_results.append(result)

            row = {
                "coverage": coverage,
                "error_rate": error_rate,
                "replicates": REPLICATES,

                "average_depth": mean(
                    r["average_depth"] for r in replicate_results
                ),

                "average_coverage_breadth": mean(
                    r["coverage_breadth"] for r in replicate_results
                ),

                "average_minimum_depth": mean(
                    r["minimum_depth"] for r in replicate_results
                ),

                "average_maximum_depth": mean(
                    r["maximum_depth"] for r in replicate_results
                ),

                "average_accuracy": mean(
                    r["accuracy"] for r in replicate_results
                ),

                "average_substitutions": mean(
                    r["substitutions"] for r in replicate_results
                ),

                "average_edit_distance": mean(
                    r["edit_distance"] for r in replicate_results
                ),

                "average_low_confidence_positions": mean(
                    r["low_confidence_positions"]
                    for r in replicate_results
                ),

                "average_ties": mean(
                    r["ties"] for r in replicate_results
                ),

                "average_uncovered_positions": mean(
                    r["uncovered_positions"]
                    for r in replicate_results
                )
            }

            rows.append(row)

            print(
                f"Coverage: {coverage:2d} | "
                f"Error rate: {error_rate:.0%} | "
                f"Accuracy: {row['average_accuracy']:.2f}% | "
                f"Breadth: {row['average_coverage_breadth']:.2f}%"
            )

    fieldnames = list(rows[0].keys())

    with RESULTS_PATH.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as csv_file:

        writer = csv.DictWriter(
            csv_file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(rows)

    print("\n" + "=" * 75)
    print("All experiments completed successfully.")
    print(f"Results saved to: {RESULTS_PATH}")


if __name__ == "__main__":
    run_all_experiments()
