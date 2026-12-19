
# Project Design

## 1. Overview

The Consensus Sequence Builder reconstructs a consensus DNA sequence from multiple positioned sequencing reads.

It uses base counting and majority voting to determine the most supported nucleotide at each reference position. It also identifies uncertain positions and evaluates the generated consensus against a known reference sequence.

## 2. Main Components

### Input Handler
- Loads the reference sequence from a text file.
- Loads positioned reads from a JSON file.
- Validates DNA symbols, read coordinates, and input formats.

### Read Simulator
- Generates positioned reads from a known reference.
- Supports configurable coverage, read length, and sequencing error rate.
- Uses a random seed to make experiments reproducible.
- Introduces substitution errors.

### Consensus Builder
- Counts A, C, G, T, and N at every reference position.
- Calculates sequencing depth.
- Selects the most frequent nucleotide using majority voting.
- Reports ties and low-confidence positions.

### Evaluation Module
- Compares the consensus with the known reference.
- Reports substitutions and unresolved positions.
- Calculates Levenshtein edit distance and accuracy.

### Utilities
- Saves the consensus report as a text file.
- Saves per-position base counts and confidence information as a CSV file.

## 3. Consensus Decision Rule

The program uses majority voting.

At each reference position:

1. Count the support for A, C, G, T, and N.
2. Calculate the total depth by summing all base counts.
3. Select the nucleotide with the highest count.
4. If multiple nucleotides have the same highest count, report N as a tie.
5. If the position has no reads, report N as an uncovered position.

Confidence is calculated as:

Confidence = Highest base count / Total depth

The program uses the following thresholds:

- Minimum depth: 3
- Minimum confidence: 0.60

A position is marked as low-confidence if its depth is below the minimum depth, its confidence is below the minimum confidence, or its consensus is N.

A clear majority base can still be reported when the position is flagged as low-confidence.

## 4. Evaluation Rules

The consensus is compared with the known reference.

The evaluation reports:

- Substitution count and positions.
- Unresolved consensus positions.
- Levenshtein edit distance.
- Consensus accuracy.

Accuracy is calculated using comparable positions only. Positions containing N in the consensus or reference are excluded from the accuracy calculation.

Edit distance is calculated over the complete sequences and includes substitutions, insertions, and deletions.

## 5. Experiment Design

The experiment module investigates the effect of sequencing coverage and error rate.

Coverage levels:
- 2
- 5
- 10
- 20

Error rates:
- 0%
- 1%
- 5%
- 10%
- 20%

Each combination is repeated 20 times using reproducible random seeds.

The experiments record average depth, coverage breadth, accuracy, substitutions, edit distance, ties, and unresolved positions.

## 6. Workflow

1. Load the reference sequence and positioned reads.
2. Validate the input data.
3. Count nucleotide support at each reference position.
4. Calculate depth and build the consensus.
5. Identify ties, uncovered positions, and low-confidence positions.
6. Evaluate the consensus against the reference.
7. Save the report and position counts.
8. Run controlled experiments and save the aggregated results.
