# Table 5 of "Does AI Cheapen Talk?" without Stata

A translation to R of the authors' Stata script for Table 5, the table behind the paper's 4 to 9 percent, and a second calculation in Python.
See [the report](../IMPROVEMENT-REPORT.md) for what was checked and what this does not do. The [top README](../README.md) says where to get the inputs and how to run.

- `code/table5.R`: builds the outcomes and runs the eight regressions (the authors' `accuracy-table.do`). Writes `out/table5.csv`.
- `code/compare.R`: compares the result with the table in the authors' files, cell by cell. Writes `out/checks.txt` and `out/cells.csv`.
- `code/second_check.py`: the same regressions written out with dummy variables, and the counts of Tables 3 and 4. Writes `out/second_check.txt`.
- `review/second_agent_check.py`: a second agent's own calculation of the four main coefficients, and checks of the data file. Its result is
  `out/second_agent_check.txt`.
- `out/choices.tsv`: choices the paper does not state.
