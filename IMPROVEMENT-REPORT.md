# Improvement report: ChatGPT and the screening of job and startup pitches

| | |
|---|---|
| Study | Does AI Cheapen Talk? Theory and Evidence From Global Entrepreneurship and Hiring |
| Authors | Bo Cowgill, Pablo Hernández-Lagos and Nataliya Langburd Wright, 2026 |
| Version used | IZA Discussion Paper 18442, March 2026, https://www.iza.org/publications/dp/18442, with the replication files of the journal article, https://doi.org/10.1287/mnsc.2024.07027 |
| Census score before | 4 of 7: licensed software, needs Stata; code and data are public |
| Census score after | 6 of 7: runs from the authors' processed data and matches; mark "our translation". The raw survey files are not distributed |
| Date | 23 December 2026 |
| Done by | Claude Opus 5.6 (claude-opus-5-6), plan and build; a second Claude Opus 5.6 agent, check, corrections to this report and layout of the repository; under the census project's improvement protocol |
| Cost | 2.29 dollars at API list prices: 1.12 for the searches, the code and its checks and 1.17 for the second check and this repository |

## 1. Summary
The authors publish their data and code, but the code needs Stata, which is paid software. This repository translates to R the script for Table 5, the table
behind the headline of 4 to 9 percent, and runs it on the authors' data. All 40 numbers of the table come out as printed.

## 2. What the authors published
The journal distributes a package with the cleaned data (6,440 evaluations), the Stata scripts, two R scripts, a Mathematica notebook and the
tables. The raw survey files are not distributed. Places searched for anything more, on 22 and 23 December 2026: DataCite (which covers Harvard Dataverse, openICPSR, Zenodo and
Dryad), GitHub and Zenodo returned nothing. The study's registration on OSF holds no files. The journal's article page refuses scripts and was not read.

## 3. What was improved
- **The translation** (`code/table5.R`). It builds the squared error and the two log outcomes, then runs the eight regressions of Table 5, with errors
  clustered by receiver.
- **The comparison** (`code/compare.R`) with the table in the authors' package.
- **A second calculation** (`code/second_check.py`) in Python, which shares no code with the first and uses no regression package.

All three are in the folder `improved/`. Paths below are given from there.

## 4. How it was checked
The checks in the table were run by the agent that wrote the code. A second agent then ran every script again in an empty folder and got identical files.
It also wrote its own calculation of the four main coefficients (`review/second_agent_check.py`) and got the same values. It read the
counts of Tables 3 and 4 against the paper. It found no error in the code, and it added the note on the stars below.

| Check | Result |
|---|---|
| Table 5, all cells at the printed digits: coefficients, standard errors, R squared, means, counts | 40 of 40 equal |
| Main output: log variance of belief, without and with fixed effects | 0.0431 and 0.0405, printed .043 and .041 |
| Main output: log squared error, without and with fixed effects | 0.0920 and 0.0771, printed .092 and .077 |
| Second calculation in Python | same coefficients; largest relative gap 0.00008, in a standard error |
| Table 3 of the paper (beliefs against true expertise) counted from the data | all cells equal; chi squared 37.3575, printed 37.3575 |
| Table 4 of the paper (squared errors with and without ChatGPT) | all cells equal; chi squared 16.7709, printed 16.7709 |
| The comparison script, given a table with one changed cell | reports the changed cell |

Three notes on the paper's numbers. None changes a coefficient or a standard error of Table 5.

- Table 4 counts 6,440 evaluations. Two of them have no recorded belief, and the authors' script files them under the largest error, because Stata treats
  a missing value as a very large number. Without them the chi squared is 16.9464.
- The 4 to 9 percent reads the log coefficients (.041 to .092) as percents. Converted exactly, they are 4.1 to 9.6 percent.
- The stars of Table 5 do not follow the note under it. The note gives one star for p below 0.05, two for 0.01 and three for 0.001. The stars follow 0.10,
  0.05 and 0.01, the levels set in the authors' script. Three columns are affected (p-values from `out/table5.csv`). Column 2 has p = 0.0014 and three stars.
  Column 7 (log squared error) has p = 0.017 and two stars. Column 8 (the same with fixed effects) has p = 0.060 and one star.

## 5. What it does not do
- It does not start from the raw survey answers. They are not distributed, so the cleaning of the data cannot be checked.
- It covers Table 5, not the other tables, the figures or the theory.
- It does not compare with the text of the journal article, which was not read. The tables in the journal's package equal Tables 2 and 5 of the discussion paper.
- It takes no view on the design of the experiment or on the choice of outcomes. The headline is the log results: in levels, the squared error does not change detectably (columns 5 and 6).

## 6. Choices the paper does not state
Three, in `out/choices.tsv`. The one that matters is how standard errors are corrected for the number of fixed effects. The translation follows the documented rule of
the Stata command the authors used.

## 7. How to get the data
The authors' package is on the journal's page, behind a form with terms of use: the files are for verifying the paper's results. It was obtained on 22 December
2026. The repository holds no data and none of the authors' files.

## 8. How to run it
R 4.4.0 with haven 2.5.4 and fixest 0.14.0; Python 3 with numpy and pandas, and scipy for `review/`. Unzip the authors' files in `improved/inputs/`. It takes a few seconds.

From the folder `improved/`:

```
P=inputs/CheapTalkAI-Replication-main
Rscript code/table5.R $P out
Rscript code/compare.R $P out
python3 -I code/second_check.py $P out
python3 -I review/second_agent_check.py $P > out/second_agent_check.txt
```

## 9. Files
- Top folder: `README.md`, this report, `.gitignore`.
- `improved/code/`: the three scripts of section 3.
- `improved/review/`: the second agent's own calculation.
- `improved/out/`: the results. `table5.csv` (the eight regressions), `cells.csv` and `checks.txt` (the comparison), `second_check.txt`, `second_agent_check.txt`, `choices.tsv`.
- `improved/README.md`: what the scripts do.
- The authors' files are not copied here. The top `README.md` says where to get them.
