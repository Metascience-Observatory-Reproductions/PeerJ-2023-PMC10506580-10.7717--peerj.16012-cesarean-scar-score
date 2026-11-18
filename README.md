# Reproducing data in "Predictive value of abdominal wall scar score for pelvic floor function rehabilitation, vaginal microecology and complications after cesarean section" with a random number generator

**Summary**

- 955 numeric cells of the supplement "Raw data" (two sheets, 120 women) are reproduced exactly at their printed precision by MATLAB `rng(0)` followed by consecutive `randn` calls: six columns the screen reported (720 cells) and two columns that sit between them in the stream (235 cells).
- Each column is `mean + SD * randn(n,1)`, rounded to the printed precision. The mean and SD are the "mean ± SD" the paper prints for that group in Table 1 and Table 2. The paper names SPSS only and does not say that any value was simulated.
- The supplement's own mean and SD differ from the printed ones in all 16 group-column pairs, and the printed t-values follow from the printed mean ± SD, not from the supplement's rows.
- The categorical columns (strength grades, microecology, complications) are consistent with Tables 2-4 but are not matched to this stream.

## Paper

Yanhong Yang, Hailan Yang, Jingru Ji, Ye Zhao, Yinfang He, Junyan Wu. "Predictive value of abdominal wall scar score for pelvic floor function rehabilitation, vaginal microecology and complications after cesarean section". *PeerJ* 11, e16012 (2023). DOI: [10.7717/peerj.16012](https://doi.org/10.7717/peerj.16012). Europe PMC: [PMC10506580](https://europepmc.org/article/PMC/PMC10506580).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

The data are the two sheets of `peerj-11-16012-s001.xlsx` ("Supplemental Information 1 Raw data."): `Observers` (52 rows) and `Control group` (68 rows), transcribed unchanged into `observers.csv` and `control_group.csv`. Each row has Age, Gestational age, Height, Weight, Number of pregnancies, Operation time, two muscle strength grades, Pelvic floor muscle potential, Pelvic floor dysfunction score, six vaginal microecology results and a complication.

What the paper says about them:

- Methods, Study subjects: "120 pregnant women who underwent cesarean section in our hospital from January to December 2022 were selected."
- Table 1 caption: "Comparison of general data of 120 pregnant women who underwent cesarean section again from January to December 2022."
- Data Availability: "The raw data are available in the Supplemental Files."
- Statistical analysis: "SPSS 21.0 was used for analysis." The paper does not mention MATLAB, simulation, random numbers or synthetic data.

## Finding

One MATLAB session reproduces the columns, drawn in this order (the positions are 0-based `randn` outputs after `rng(0)`):

```matlab
rng(0);
% sheet "Observers" (observation group, n = 52): Table 1 / Table 2 mean ± SD
obsAge         = round(28.28 + 2.42*randn(52,1));            % Age (years), draws 0-51
obsGestAge     = round(39.15 + 1.28*randn(52,1));            % Gestational age (weeks), draws 52-103
obsHeight      = round(10*(158.43 + 7.21*randn(52,1)))/10;   % Height (cm), draws 104-155
obsWeight      = round(100*(56.12 + 6.73*randn(52,1)))/100;  % Weight (kg), draws 156-207
obsPregnancies = round(2.50 + 0.31*randn(52,1));             % Number of pregnancies, draws 208-259
obsOpTime      = round(86.58 + 28.01*randn(52,1));           % Operation time (min), draws 260-311
randn(104,1);                                                % draws 312-415, matched to no column
% sheet "Control group" (control group, n = 68): the same eight columns, 8 x 68 draws
ctlAge         = round(28.16 + 2.38*randn(68,1));            % Age (years), draws 416-483
ctlGestAge     = round(38.87 + 1.39*randn(68,1));            % Gestational age (weeks), draws 484-551
ctlHeight      = round(10*(159.43 + 7.12*randn(68,1)))/10;   % Height (cm), draws 552-619
ctlWeight      = round(100*(58.32 + 6.32*randn(68,1)))/100;  % Weight (kg), draws 620-687
ctlPregnancies = round(2.55 + 0.37*randn(68,1));             % Number of pregnancies, draws 688-755
ctlOpTime      = round(84.26 + 26.35*randn(68,1));           % Operation time (min), draws 756-823
ctlPFMP        = round(20.03 + 2.28*randn(68,1));            % Pelvic floor muscle potential, draws 824-891
ctlPFDS        = round(42.35 + 4.46*randn(68,1));            % Pelvic floor dysfunction score, draws 892-959
% sheet "Observers" again
obsPFMP        = round(24.54 + 2.36*randn(52,1));            % Pelvic floor muscle potential, draws 960-1011
obsPFDS        = round(34.64 + 4.22*randn(52,1));            % Pelvic floor dysfunction score, draws 1012-1063
% the generated columns, one row per woman
observers = [obsAge obsGestAge obsHeight obsWeight obsPregnancies obsOpTime obsPFMP obsPFDS];
control   = [ctlAge ctlGestAge ctlHeight ctlWeight ctlPregnancies ctlOpTime ctlPFMP ctlPFDS];
disp(observers); disp(control);
```

- **Distributions.** All columns are normal draws, rounded to integers (Age, Gestational age, Number of pregnancies, Operation time, the two Pelvic floor scores), to one decimal (Height) or to two decimals (Weight). The means and SDs are not fitted: they are the values printed in Tables 1 and 2.
- **Stream positions.** The twelve blocks the screen reported (six columns, two sheets) lie at consecutive positions between draw 0 and draw 1063; Gestational age and Number of pregnancies fill the gaps between them (positions 52, 208, 484, 688). Only draws 312-415 are unused.
- **Strength of the evidence.** Gestational age and Number of pregnancies take only a few values, so each is weak evidence on its own; they are claimed because they sit at the positions the other columns leave open and reproduce with the printed parameters. The screen alone reported Observers Gestational age as a lower-tier match (`screen/`).
- **Derived columns.** None.

`replay.py` prints one line per column and ends with the line

`955 of 955 claimed cells reproduced at the printed precision (720 in the six screened columns, 235 in Gestational age and Number of pregnancies; 5 Control group Gestational age cells not claimed).`

## Published vs generated values

Sheet "Observers" (observation group), rows 1-3 and 52:

<table>
<tr><th rowspan="2">Number</th><th colspan="2">Age (years)</th><th colspan="2">Height (cm)</th><th colspan="2">Weight (kg)</th><th colspan="2">Operation time (min)</th><th colspan="2">Pelvic floor muscle potential</th><th colspan="2">Pelvic floor dysfunction score</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>30</td><td>30</td><td>160.6</td><td>160.6</td><td>51.31</td><td>51.31</td><td>115</td><td>115</td><td>24</td><td>24</td><td>24</td><td>24</td></tr>
<tr><td>2</td><td>33</td><td>33</td><td>154.1</td><td>154.1</td><td>65.21</td><td>65.21</td><td>40</td><td>40</td><td>23</td><td>23</td><td>37</td><td>37</td></tr>
<tr><td>3</td><td>23</td><td>23</td><td>162</td><td>162</td><td>54.61</td><td>54.61</td><td>70</td><td>70</td><td>27</td><td>27</td><td>42</td><td>42</td></tr>
<tr><td>52</td><td>28</td><td>28</td><td>157.5</td><td>157.5</td><td>49.78</td><td>49.78</td><td>83</td><td>83</td><td>25</td><td>25</td><td>39</td><td>39</td></tr>
</table>

Sheet "Control group", rows 1-3 and 68:

<table>
<tr><th rowspan="2">Number</th><th colspan="2">Age (years)</th><th colspan="2">Height (cm)</th><th colspan="2">Weight (kg)</th><th colspan="2">Operation time (min)</th><th colspan="2">Pelvic floor muscle potential</th><th colspan="2">Pelvic floor dysfunction score</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>1</td><td>27</td><td>27</td><td>166.4</td><td>166.4</td><td>64.16</td><td>64.16</td><td>72</td><td>72</td><td>19</td><td>19</td><td>41</td><td>41</td></tr>
<tr><td>2</td><td>27</td><td>27</td><td>157.3</td><td>157.3</td><td>60.01</td><td>60.01</td><td>108</td><td>108</td><td>19</td><td>19</td><td>44</td><td>44</td></tr>
<tr><td>3</td><td>27</td><td>27</td><td>167.6</td><td>167.6</td><td>62.38</td><td>62.38</td><td>48</td><td>48</td><td>18</td><td>18</td><td>37</td><td>37</td></tr>
<tr><td>68</td><td>30</td><td>30</td><td>173.9</td><td>173.9</td><td>60.91</td><td>60.91</td><td>36</td><td>36</td><td>24</td><td>24</td><td>43</td><td>43</td></tr>
</table>


Generated values are rounded as printed. `compare.csv` has all 120 rows and all eight numeric columns, with the exact generated value and the difference.

## Supporting observations (`python checks.py`)

1. **Printed mean ± SD are not the supplement's mean ± SD.** None of the 16 printed pairs (Tables 1 and 2) equals the mean and SD of the supplement's rows at two decimals. Examples: Control Height printed 159.43 ± 7.12, supplement 161.12 ± 6.40; Observers Age printed 28.28 ± 2.42, supplement 28.90 ± 3.09. The printed pairs are the generator's parameters.
2. **Printed t-values follow from the printed summaries.** All eight t-values in Tables 1-2 equal the pooled t recomputed from the printed mean ± SD (for example Height 0.758, Pelvic floor muscle potential 10.576). Recomputed from the supplement's rows they differ: Age 1.658 against 0.272 printed, Height 2.789 (P = 0.006) against 0.758 (P = 0.450).
3. **The stream positions are selective.** For each column, at every other start position among the 1,200 exported draws, at least 11 cells differ for Observers Number of pregnancies, 22 for Control Number of pregnancies, 31 for the two Gestational age columns, and 38 for each of the twelve screened blocks.
4. **Categorical columns agree with the tables.** All 48 counts in Tables 2 and 3 equal the supplement's counts, and the printed chi-square values match the recomputed ones to within 0.004 (Table 2: 20.731 and 20.993 against 20.735 and 20.995; LE 17.469 against 17.471).
5. **Table 4.** The printed rows sum to 7 (control) and 2 (observation), as do the supplement's Complication entries, but "Total incidence" is printed as 10 (14.71) and 1 (1.92). The printed chi-square 4.784 (P 0.029) is 5.783 (P 0.016) from the printed totals and 1.766 (P 0.184) from the row counts.
6. **Inclusion criteria.** Methods give "gestational age was 37–42 weeks": Control row 40 has 36. Methods also list "only one previous cesarean section"; one Control row has Number of pregnancies 1 (the paper does not say how this column was counted).
7. **Control gestational age.** Rounded only, 5 of 68 cells differ. Limited to 37-42 weeks, 2 differ (see below).

## Not explained

- **Control Gestational age, Numbers 14, 24, 26, 38 and 47** (not claimed). Published 37, 42, 37, 37, 37; generated 36.44, 42.74, 36.29, 35.63, 39.21. Numbers 14, 24, 26 and 38 equal the generated value limited to the 37-42 weeks inclusion range, but Number 40 (generated 36.32, published 36) is not limited, and Number 47 differs by 2.2 weeks.
- **Draws 312-415** (two blocks of 52) match no column of either sheet.
- **The categorical columns** (strength grades, six microecology results, Complication) are text. The screen filed no match for them, and they were not tested against any generator here.
- **The abdominal scar score**, which defines the groups ("observation group (score ≥ 60, n = 52)", Abstract) and the ROC curves (Figures 1-3), is not in the supplement.
- Why the printed mean ± SD are the generator's parameters but not the supplement's own summaries, and why Table 4's totals differ from its rows.

## Open checks

- `replay.m` was run under GNU Octave (values read from `matlab_randn_seed0.csv`); its MATLAB branch (`rng(0); randn(1200,1)`) was not run in this review.
- No earlier version (preprint, thesis) of the data was searched for.
- The categorical columns were not tested against other generators.

## Technical notes

- MATLAB's `randn` is a ziggurat transform of the Mersenne Twister, with no NumPy equivalent. `matlab_randn_seed0.csv` holds the first 1,200 values of `rng(0); randn(1200,1)`, exported from MATLAB R2026b. In the screen's index this stream appears as `matlab:normal`, seed 0 (identical to seed 5489, MATLAB's default).
- Positions count `randn` outputs, not 32-bit words. Rounding is half away from zero (MATLAB `round`).

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | peerj-11-16012-s001.xlsx [Control group], column 'Age (years)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 416–483 | — of 68 |
| F1B2 | peerj-11-16012-s001.xlsx [Control group], column 'Height (cm)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 552–619 | — of 68 |
| F1B3 | peerj-11-16012-s001.xlsx [Control group], column 'Weight (kg)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 620–687 | — of 68 |
| F1B4 | peerj-11-16012-s001.xlsx [Control group], column 'Operation time (min)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 756–823 | — of 68 |
| F1B5 | peerj-11-16012-s001.xlsx [Control group], column 'Pelvic floor muscle potential' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 824–891 | — of 68 |
| F1B6 | peerj-11-16012-s001.xlsx [Control group], column 'Pelvic floor dysfunction score' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 892–959 | — of 68 |
| F2B1 | peerj-11-16012-s001.xlsx [Observers], column 'Age (years)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 0–51 | — of 52 |
| F2B2 | peerj-11-16012-s001.xlsx [Observers], column 'Height (cm)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 104–155 | — of 52 |
| F2B3 | peerj-11-16012-s001.xlsx [Observers], column 'Weight (kg)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 156–207 | — of 52 |
| F2B4 | peerj-11-16012-s001.xlsx [Observers], column 'Operation time (min)' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 260–311 | — of 52 |
| F2B5 | peerj-11-16012-s001.xlsx [Observers], column 'Pelvic floor muscle potential' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 960–1011 | — of 52 |
| F2B6 | peerj-11-16012-s001.xlsx [Observers], column 'Pelvic floor dysfunction score' | `matlab:normal`, seed 0: not replayed by the kit (matlab streams need matlab itself) | — | 1012–1063 | — of 52 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `observers.csv`, `control_group.csv` | the two sheets of the supplement, transcribed |
| `paper_tables.csv` | Tables 1-4 as printed |
| `matlab_randn_seed0.csv` | first 1,200 values of `rng(0); randn` (exported from MATLAB R2026b) |
| `replay.py` | regenerates the cells with NumPy, compares them, writes `compare.csv` |
| `replay.m` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | the supporting observations above |
| `compare.csv` | published, generated and difference for every numeric cell |
| `screen/` | `rngdetect screen` output for Gestational age and Number of pregnancies |
| `requirements.txt` | `numpy`, `scipy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "This work was supported by the Applied Basic Youth Project of Shanxi Province (No. 201901D211479). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
