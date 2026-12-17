# Consensus Sequence Builder from Noisy Reads

A Python-based bioinformatics project that builds consensus DNA sequences from positioned sequencing reads containing controlled errors. The project investigates how sequencing coverage and error rates affect consensus accuracy.

## 1. Course Information

- **Course:** Introduction to Bioinformatics
- **University:** Benha University
- **Faculty:** Faculty of Computers and Artificial Intelligence
- **Department:** Scientific Computing
- **Academic Year:** 2026/2027
- **Project Number:** 14
- **Project Level:** Intermediate to Advanced

## 2. Project Overview

Sequencing reads may contain errors caused by the sequencing process. This project aims to reconstruct a reliable consensus DNA sequence from multiple positioned reads.

The program will analyze the support for each nucleotide at every reference position, calculate sequencing depth, select a consensus base, and report uncertain positions.

It will also evaluate the consensus against a known reference sequence and investigate how different coverage levels and sequencing error rates affect the final accuracy.

## 3. Project Objectives

- Read positioned DNA reads and validate their coordinates and nucleotide symbols.
- Count A, C, G, T, and N support at every reference position.
- Calculate sequencing depth at each position.
- Build a consensus sequence using a documented decision rule.
- Identify ties and low-confidence positions.
- Compare the generated consensus with a known reference.
- Calculate substitutions and edit distance.
- Perform controlled experiments with different coverage levels and error rates.
- Analyze cases where consensus generation fails or becomes less accurate.

## 4. Team Members and Responsibilities

| Team Member | GitHub Username | Responsibility |
|---|---|---|
| Rahma Mosaad Ibrahim | [@Rahma236](https://github.com/Rahma236) | Sequencing Experiment Lead |
| Rodina Abd El-Ghaffar Mohamed Soliman | [@Rodina878](https://github.com/Rodina878) | Read Simulator Developer |
| Omnia Ali Mohamed Mahmoud Shaqran | [@oaly967-hue](https://github.com/oaly967-hue) | Input and Validation Developer |
| Omnia Magdy Taha Mohamed | [@omnia-magdy](https://github.com/omnia-magdy) | Consensus Developer |
| Heba Mahmoud Ahmed Mohamed | [@heba-6](https://github.com/heba-6) | Evaluation Developer |
| Rawda Ahmed Mohamed Saber | [@Rawda-Ahmed2](https://github.com/Rawda-Ahmed2) | Testing and Integration Lead |

*Note: The responsibilities above represent the team's agreed task distribution. All team members collaborate and support one another during development and integration.*

## 5. Project Requirements

### Core Functionalities

1. **Input and Validation**
   - Read the reference sequence and positioned DNA reads.
   - Validate read coordinates and nucleotide symbols.
   - Handle invalid input appropriately.

2. **Base Counting and Coverage**
   - Count A, C, G, T, and N at each reference position.
   - Calculate the depth of coverage for every position.

3. **Consensus Generation**
   - Select the consensus base using a documented rule.
   - Detect ties between supported bases.
   - Identify low-confidence positions.

4. **Accuracy Evaluation**
   - Compare the consensus sequence with the known reference.
   - Calculate the number of substitutions.
   - Calculate edit distance.

5. **Controlled Experiments**
   - Generate datasets with different coverage levels.
   - Vary the sequencing error rate.
   - Measure changes in consensus accuracy.
   - Explain the limitations and failure cases.

## 6. Suggested Project Structure

```text

consensus-sequence-builder/
│
├── README.md
├── .gitignore
│
├── data/
│   ├── reference/
│   │   ├── reference.txt
│   │   └── experiment_reference.txt
│   └── reads/
│       └── reads.json
│
├── src/
│   ├── main.py
│   ├── read_simulator.py
│   ├── input_handler.py
│   ├── consensus.py
│   ├── evaluation.py
│   └── utils.py
│
├── tests/
│   ├── test_simulator.py
│   ├── test_input_handler.py
│   ├── test_consensus.py
│   └── test_evaluation.py
│
├── experiments/
│   └── run_experiments.py
│
├── results/
│   ├── consensus_report.txt
│   ├── position_counts.csv
│   └── experiment_results.csv
│
└── docs/
    ├── DESIGN.md
    ├── WEEKLY_LOG.md
    └── FAILURE_LOG.md

```


## 7. Technologies and Tools

- **Programming Language:** Python 3.10+
- **Libraries:** Python Standard Library
- **Version Control:** Git and GitHub
- **Development Environment:** Visual Studio Code / Jupyter Notebook

## 8. Project Timeline

| Phase | Weeks | Main Activities |
|---|---|---|
| Month 1 | 1–4 | Define consensus and error models, prepare reference cases, and implement input handling. |
| Month 2 | 5–8 | Implement read simulation and base counting, then demonstrate the first consensus. |
| Month 3 | 9–12 | Add confidence measures, coverage and error experiments, evaluation, and tests. |
| Month 4 | 13–16 | Analyze limitations, finalize software and documentation, and prepare the presentation. |

## 9. Expected Deliverables

- Read simulator.
- Consensus builder.
- Experiment datasets.
- Accuracy and evaluation tables.
- Automated tests.
- Project report.
- Final presentation.

## 10. Testing and Validation

The project will include:

- Unit tests for the main modules.
- At least one known-answer example.
- Manual verification of base counts on small datasets.
- Tests for invalid input and edge cases.
- Analysis of failure cases and project limitations.

### Current Test Results

- Total automated unit tests: 47
- Passed tests: 47
- Failed tests: 0

The main pipeline and controlled experiments were also executed successfully.

## 11. Minimum Success Criteria

- Base counts must match the input reads exactly.
- The program must generate a consensus sequence using a documented rule.
- The project must quantify how consensus accuracy changes with sequencing coverage.
- The results must be reproducible and supported by tests.

## 12. Project Status

**Currently:** Core Implementation and Testing Completed.
Controlled Experiments Executed. Documentation and Final Submission Preparation in Progress.

