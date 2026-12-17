
from pathlib import Path

from src.input_handler import load_reference, load_reads
from src.consensus import count_bases, call_consensus
from src.evaluation import compare_sequences
from src.utils import save_text_report, save_position_counts


# Project paths
PROJECT_ROOT = Path(__file__).resolve().parents[1]

REFERENCE_PATH = PROJECT_ROOT / "data" / "reference" / "reference.txt"
READS_PATH = PROJECT_ROOT / "data" / "reads" / "reads.json"

RESULTS_DIR = PROJECT_ROOT / "results"

REPORT_PATH = RESULTS_DIR / "consensus_report.txt"
COUNTS_PATH = RESULTS_DIR / "position_counts.csv"


# Consensus settings
MIN_DEPTH = 3
MIN_CONFIDENCE = 0.60


def display_base_counts(position_details):
    """Display base counts and sequencing depth for each position."""

    print("\nBASE COUNTS AND COVERAGE")
    print("-" * 75)

    print(
        f"{'Position':<10}"
        f"{'A':<8}{'C':<8}{'G':<8}{'T':<8}{'N':<8}"
        f"{'Depth':<8}"
    )

    for item in position_details:
        counts = item["counts"]

        print(
            f"{item['position']:<10}"
            f"{counts['A']:<8}"
            f"{counts['C']:<8}"
            f"{counts['G']:<8}"
            f"{counts['T']:<8}"
            f"{counts['N']:<8}"
            f"{item['depth']:<8}"
        )


def display_consensus(consensus_result):
    """Display consensus and confidence information."""

    print("\nCONSENSUS RESULT")
    print("-" * 75)

    print(f"Consensus sequence: {consensus_result['consensus']}")
    print(f"Tie positions: {consensus_result['ties']}")

    print(
        "Low-confidence positions: "
        f"{consensus_result['low_confidence_positions']}"
    )

    print(
        "Uncovered positions: "
        f"{consensus_result['uncovered_positions']}"
    )


def display_evaluation(evaluation):
    """Display comparison results against the reference."""

    print("\nEVALUATION")
    print("-" * 75)

    print(f"Number of substitutions: {evaluation['substitution_count']}")
    print(f"Edit distance: {evaluation['edit_distance']}")

    if evaluation["accuracy"] is not None:
        print(f"Accuracy: {evaluation['accuracy']:.2f}%")
    else:
        print("Accuracy: Not available")

    print(f"Comparable positions: {evaluation['comparable_positions']}")
    print(f"Unresolved positions: {evaluation['unresolved_positions']}")

    if evaluation["substitutions"]:
        print("\nDetected substitutions:")

        for substitution in evaluation["substitutions"]:
            print(
                f"Position {substitution['position']}: "
                f"{substitution['reference']} -> "
                f"{substitution['consensus']}"
            )
    else:
        print("\nNo substitutions detected.")


def save_results(reference, reads, consensus_result, evaluation):
    """Save the final report and position counts."""

    accuracy = evaluation["accuracy"]

    if accuracy is None:
        accuracy_text = "Not available"
    else:
        accuracy_text = f"{accuracy:.2f}%"

    report_content = f"""
CONSENSUS SEQUENCE BUILDER REPORT
=================================

Reference sequence:
{reference}

Consensus sequence:
{consensus_result['consensus']}

Reference length:
{len(reference)}

Number of reads:
{len(reads)}

Consensus settings:
Minimum depth: {MIN_DEPTH}
Minimum confidence: {MIN_CONFIDENCE}

Accuracy:
{accuracy_text}

Comparable positions:
{evaluation['comparable_positions']}

Substitution count:
{evaluation['substitution_count']}

Substitutions:
{evaluation['substitutions']}

Edit distance:
{evaluation['edit_distance']}

Unresolved positions:
{evaluation['unresolved_positions']}

Tie positions:
{consensus_result['ties']}

Low-confidence positions:
{consensus_result['low_confidence_positions']}

Uncovered positions:
{consensus_result['uncovered_positions']}
"""

    save_text_report(report_content, REPORT_PATH)

    save_position_counts(
        consensus_result["position_details"],
        COUNTS_PATH
    )

    print("\nRESULT FILES SAVED")
    print("-" * 75)
    print(f"Report: {REPORT_PATH}")
    print(f"Position counts: {COUNTS_PATH}")


def main():
    """Run the complete consensus sequence building pipeline."""

    print("=" * 75)
    print("CONSENSUS SEQUENCE BUILDER")
    print("=" * 75)

    try:
        # Step 1: Load reference and reads
        reference = load_reference(REFERENCE_PATH)
        reads = load_reads(READS_PATH)

        print(f"\nReference sequence: {reference}")
        print(f"Reference length: {len(reference)}")
        print(f"Number of reads: {len(reads)}")

        # Step 2: Count bases and calculate coverage
        base_counts = count_bases(len(reference), reads)

        print("\nInput validation completed successfully.")
        display_base_counts(base_counts)

        # Step 3: Build consensus sequence
        consensus_result = call_consensus(
            reference_length=len(reference),
            reads=reads,
            min_depth=MIN_DEPTH,
            min_confidence=MIN_CONFIDENCE
        )

        display_consensus(consensus_result)

        # Step 4: Evaluate consensus
        evaluation = compare_sequences(
            reference,
            consensus_result["consensus"]
        )

        display_evaluation(evaluation)

        # Step 5: Save results
        save_results(
            reference,
            reads,
            consensus_result,
            evaluation
        )

        print("\n" + "=" * 75)
        print("PIPELINE COMPLETED SUCCESSFULLY")
        print("=" * 75)

    except (FileNotFoundError, ValueError) as error:
        print(f"\nERROR: {error}")


if __name__ == "__main__":
    main()
