# Improvement of "Does AI Cheapen Talk? Theory and Evidence From Global Entrepreneurship and Hiring" (Cowgill, Hernández-Lagos and Langburd Wright, 2026)

IZA Discussion Paper 18442, March 2026. The journal article is in Management Science.

**What was improved, and how it was checked: see the report, [IMPROVEMENT-REPORT.md](IMPROVEMENT-REPORT.md).**

This repository holds one improvement made by the census of quantitative analyses of AI and the US economy. The authors' code for the table
behind the headline runs only in Stata, a licensed program. This is a translation of it to R, with a second calculation in Python. It is not the
authors' code. Everything is in `improved/`. It holds none of the authors' materials and no data.

**Result.** The headline is that access to ChatGPT lowers screening accuracy by 4 to 9 percent. It rests on four coefficients of Table 5, printed .043, .041,
.092 and .077. Here they are 0.0431, 0.0405, 0.0920 and 0.0771. All 40 numbers of the table come out as printed.

## Where to get the original materials

- **The paper**: https://www.iza.org/publications/dp/18442.
- **The authors' replication files** (the cleaned data, their scripts and tables): the supplemental material of the journal article,
  https://doi.org/10.1287/mnsc.2024.07027. The journal gives them for verifying the paper's results, so nothing of them is copied here. The file used is
  `mnsc.2024.07027.zip`, 381,485 bytes, sha256 `62ff43c9d501405459e554e51ba14b0e78e46ec6e5f708188cfcd2ff3b74f19b`.
- **The raw survey files**: not distributed.

## Running

R 4.4.0 with haven 2.5.4 and fixest 0.14.0. Python 3 with numpy and pandas, and scipy for `review/`. Unzip the authors' files in `improved/inputs/`. They are only
read. From the folder `improved/`:

    P=inputs/CheapTalkAI-Replication-main
    Rscript code/table5.R $P out
    Rscript code/compare.R $P out
    python3 -I code/second_check.py $P out
    python3 -I review/second_agent_check.py $P > out/second_agent_check.txt

The commands take a few seconds.
