
# Failure and Limitation Log

This document records observed limitations and experimental findings of the Consensus Sequence Builder.

| Experiment / Condition | Expected Result | Actual Result | Explanation |
|---|---|---|---|
| Low coverage (2x) | Some positions may receive insufficient read support. | Average coverage breadth was 87.46%. | Low coverage increases the probability of uncovered and low-confidence positions. |
| High error rate (20%) with coverage 2x | Consensus accuracy is expected to decrease. | Average accuracy was 91.51%. | With fewer reads, sequencing errors have a greater effect on majority voting. |
| High error rate (20%) with coverage 20x | Higher coverage is expected to reduce the effect of random errors. | Average accuracy was 99.70%. | More reads provide stronger support for the correct nucleotide. |
| Uncovered reference positions | Positions without reads cannot have a supported consensus base. | These positions were reported as N. | The program cannot infer a nucleotide when no read covers that position. |
| Tied base counts | A unique consensus base cannot be selected. | Tied positions were reported as N. | Majority voting cannot choose between equally supported bases. |
| Low-confidence positions | Weak support should be reported. | Positions below the depth or confidence thresholds were flagged. | A selected base may still be uncertain when the number of supporting reads is insufficient. |

## Known Limitations

1. The simulator introduces substitution errors only. It does not currently simulate insertions or deletions.
2. Reads are generated with fixed lengths.
3. The experiments use synthetic reference data rather than real sequencing datasets.
4. The consensus algorithm uses majority voting and does not use quality scores.
5. Accuracy excludes unresolved N positions, so it should always be interpreted together with coverage breadth and unresolved-position statistics.
6. Levenshtein edit distance treats N as a character and therefore counts an unresolved position as a difference from a known nucleotide.

## Conclusion

The experiments show that increasing sequencing coverage improves consensus accuracy and coverage breadth in the tested simulation conditions.

However, low coverage and high sequencing error rates can produce more uncertain positions, ties, and incorrect consensus calls.
