# Reproducing data in "Evolution of the educational system and micro-psychological mechanisms: a comparative study of academic motivation and engagement in Shanghai, China and Kazakhstan" with a random number generator

**Summary**

- Every cell of the supplementary file `Dataset_1_Shanghai.csv` (698 respondents × 48 columns,
  33,504 cells) is reproduced. 43 columns, 30,014 cells, equal the output of one short NumPy
  program seeded with 42; the other five columns hold the same value in every row.
- The program draws the columns in file order: `np.random.choice` with round probabilities for
  the background questions, an age from `randint` whose range depends on the study status, and
  for the 25 Likert items three normal "latent" scores per respondent plus one normal noise
  draw per item, rounded and clipped to 1–5.
- The paper presents the file as questionnaire answers: "the Shanghai sample converged from the
  initial 720 to 698 copies" (Data sources and participants). No simulation is mentioned.
- The paper's Shanghai statistics are computed from this file: all 20 Shanghai counts of Table 1,
  the Shanghai α of Table 2, the means and SDs of Table 5, and every Shanghai coefficient of
  Tables 7, 8 and 9 equal the values recomputed from it, and Figure 3 plots its means.
- The second supplementary file, `Dataset_2_Kazakhstan.csv` (611 rows), has the same layout and
  also gives every Kazakhstan statistic in the article; no seed was found for it.

**Paper.** Zhan Zhou, Aigul Alchimbayeva, Xiaogang Jin. "Evolution of the educational system and
micro-psychological mechanisms: a comparative study of academic motivation and engagement in
Shanghai, China and Kazakhstan." *Frontiers in Psychology* 2026; 17: 2005404.
[doi:10.3389/fpsyg.2026.2005404](https://doi.org/10.3389/fpsyg.2026.2005404) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13751599).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** The article's supplementary file is `Data_Sheet_1.zip` (on the
   article page, <https://doi.org/10.3389/fpsyg.2026.2005404>, under Supplementary Material; also
   at <https://pmc-oa-opendata.s3.amazonaws.com/PMC13751599.1/Data_Sheet_1.zip>). Unzip it and open
   `Dataset_1_Shanghai.csv`: rows 2–699, columns Q1 to Q19_8 (one row per respondent).
   `Dataset_1_Shanghai.csv` and `Dataset_2_Kazakhstan.csv` in this repository are unchanged copies
   of the two CSV files in the ZIP.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychology-2026-PMC13751599-10.3389--fpsyg.2026.2005404-student-motivation-survey.git
   cd Frontiers-in-Psychology-2026-PMC13751599-10.3389--fpsyg.2026.2005404-student-motivation-survey
   ```
3. **Install** Python 3, then:
   ```
   pip install -r requirements.txt
   ```
   The replay uses NumPy's legacy `RandomState` (`np.random.seed`), whose stream, `choice`,
   `randint` and `normal` have not changed between NumPy versions.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Dataset_1_Shanghai.csv: 698 rows x 48 columns; NumPy RandomState(42)
     constant columns Q1-Q4, Q17 (no draw)        3490 of 3490
     Q5 study status (choice)                      698 of 698
     Q7 age (randint by Q5)                        698 of 698
     Q6, Q8-Q13 background codes (choice)         4886 of 4886
     Q14_1-Q14_8 PET items                        5584 of 5584
     Q15_1-Q15_8 IM items                         5584 of 5584
     Q16_1-Q16_9 LE items                         6282 of 6282
     Q18, Q19_1-Q19_8 (choice)                    6282 of 6282

   33504 of 33504 cells reproduced (30014 from the seed-42 stream, 3490 in constant columns).
   ```
   Success is the last line `33504 of 33504 cells reproduced` and exit status 0. It writes
   `compare.csv`: for every row and column the published value, the generated value (for the
   Likert items, the unrounded sum before rounding) and their difference.
5. **Check it by hand, without this repository's code.** In any Python session with NumPy:
   ```python
   import numpy as np
   np.random.seed(42)
   q5 = np.random.choice([1, 2, 3], 698, p=[0.75, 0.2, 0.05])
   age = [np.random.randint(*{1: (18, 23), 2: (22, 28), 3: (26, 35)}[s]) for s in q5]
   print("Q5 rows 2-6:", q5[:5])
   print("Q7 rows 2-6:", age[:5])
   ```
   prints
   ```
   Q5 rows 2-6: [1 3 1 1 1]
   Q7 rows 2-6: [20, 29, 22, 20, 20]
   ```
   which are column Q5, rows 2–6 of `Dataset_1_Shanghai.csv` (1, 3, 1, 1, 1) and column Q7, rows
   2–6 (20, 29, 22, 20, 20).

## Dataset

The Abstract says: "Utilizing a cross-sectional survey, this study analyzed data from 1,309
university students in Shanghai, China, and Kazakhstan." Section 3.1 (Data sources and
participants) says: "This study adopted a cross-sectional questionnaire survey design" and "After
the aforementioned data screening procedures, the Shanghai sample converged from the initial 720
to 698 copies, and the Kazakhstan sample converged from 630 to 611 copies." The data availability
statement reads: "The original contributions presented in the study are included in the
article/Supplementary material, further inquiries can be directed to the corresponding author."

The ZIP holds the two datasets and `Supplementary_Material.docx`, the questionnaire in English,
Chinese and Russian. Its numbering matches the columns: Q1–Q4 consent and screening (Q4 = 1
Shanghai, 2 Kazakhstan), Q5 study status, Q6 gender, Q7 age, Q8 year of study, Q9 major, Q10
family economic status, Q11–Q12 parents' education, Q13 self-rated academic performance, Q14.1–14.8
Perceived Educational Transformation (PET; 14.5 and 14.6 reverse-scored), Q15.1–15.8 Intrinsic
Motivation (IM), Q16.1–16.9 Learning Engagement (LE), Q17 the attention check ("please select
'Mostly true of me'", code 4), Q18 and Q19 (multiple choice, one 0/1 column per option).

## Finding

```python
import csv

import numpy as np

np.random.seed(42)
n = 698  # Shanghai respondents

data = {}

# Q1-Q4: consent and screening questions, the same answer in every row (no draw)
data["Q1"] = np.ones(n, dtype=int)
data["Q2"] = np.ones(n, dtype=int)
data["Q3"] = np.ones(n, dtype=int)
data["Q4"] = np.ones(n, dtype=int)

# Q5: study status (1 undergraduate, 2 Master's, 3 doctoral)
data["Q5"] = np.random.choice([1, 2, 3], n, p=[0.75, 0.2, 0.05])

# Q7: age, one randint per respondent, its range set by the study status
age = []
for status in data["Q5"]:
    if status == 1:
        age.append(np.random.randint(18, 23))   # 18-22
    elif status == 2:
        age.append(np.random.randint(22, 28))   # 22-27
    else:
        age.append(np.random.randint(26, 35))   # 26-34
data["Q7"] = np.array(age)

# Q6, Q8-Q13: background codes, one np.random.choice call per column
data["Q6"] = np.random.choice([1, 2, 3, 4], n, p=[0.45, 0.53, 0.01, 0.01])              # gender
data["Q8"] = np.random.choice([1, 2, 3, 4, 5, 6, 7], n,
                              p=[0.2, 0.2, 0.2, 0.15, 0.1, 0.1, 0.05])                  # year of study
data["Q9"] = np.random.choice([1, 2, 3, 4, 5, 6], n, p=[0.3, 0.4, 0.1, 0.1, 0.05, 0.05])  # major
data["Q10"] = np.random.choice([1, 2, 3, 4, 5], n, p=[0.05, 0.15, 0.5, 0.2, 0.1])      # family economic status
data["Q11"] = np.random.choice([1, 2, 3, 4, 5, 6], n, p=[0.1, 0.2, 0.2, 0.3, 0.1, 0.1])  # father's education
data["Q12"] = np.random.choice([1, 2, 3, 4, 5, 6], n, p=[0.15, 0.25, 0.2, 0.25, 0.05, 0.1])  # mother's education
data["Q13"] = np.random.choice([1, 2, 3, 4, 5], n, p=[0.02, 0.08, 0.4, 0.4, 0.1])       # self-rated performance

# Three latent scores per respondent
f_pet = np.random.normal(0, 1, n)
f_im = np.random.normal(0, 1, n)
f_le = np.random.normal(0, 1, n)

# Q14_1-Q14_8 (PET): one noise draw per item; Q14_5 and Q14_6 stored reversed
for j in range(1, 9):
    noise = np.random.normal(0, 1, n)
    value = np.clip(np.round(3.6 + 0.6 * f_pet + 0.8 * noise), 1, 5)
    if j in (5, 6):
        value = 6 - value
    data[f"Q14_{j}"] = value

# Q15_1-Q15_8 (IM)
for j in range(1, 9):
    noise = np.random.normal(0, 1, n)
    data[f"Q15_{j}"] = np.clip(np.round(3.6 + 0.3 * f_pet + 0.5 * f_im + 0.75 * noise), 1, 5)

# Q16_1-Q16_9 (LE)
for j in range(1, 10):
    noise = np.random.normal(0, 1, n)
    data[f"Q16_{j}"] = np.clip(np.round(3.72 + 0.3 * f_pet + 0.2 * f_im + 0.5 * f_le + 0.75 * noise), 1, 5)

# Q17: attention-check item, 4 in every row (no draw)
data["Q17"] = np.full(n, 4)

# Q18 and Q19_1-Q19_8
data["Q18"] = np.random.choice([1, 2, 3], n, p=[0.2, 0.5, 0.3])
for j in range(1, 9):
    data[f"Q19_{j}"] = np.random.choice([0, 1], n, p=[0.6, 0.4])

# Write the file in the published column order
columns = ["Q1", "Q2", "Q3", "Q4", "Q5", "Q7", "Q6", "Q8", "Q9", "Q10", "Q11", "Q12", "Q13"]
columns += [f"Q14_{j}" for j in range(1, 9)] + [f"Q15_{j}" for j in range(1, 9)]
columns += [f"Q16_{j}" for j in range(1, 10)] + ["Q17", "Q18"] + [f"Q19_{j}" for j in range(1, 9)]
with open("Dataset_1_Shanghai_generated.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(columns)
    for i in range(n):
        writer.writerow([data[c][i] for c in columns])
```

- **Background codes.** Each coded column is one `np.random.choice` call over all 698 rows, with
  probabilities in steps of 0.05 or 0.01. Age (Q7) is drawn row by row after Q5: 18–22 for
  undergraduates, 22–27 for Master's students, 26–34 for doctoral students.
- **Likert items.** Each item is `round(constant + loadings × latent scores + weight × noise)`,
  clipped to 1–5 and written as a float (`4.0`), as in the file. PET items load on one latent
  score, IM items on two, LE items on three. Q14_5 and Q14_6 are stored as 6 minus the value, so
  that reverse-scoring them, as the paper does, gives back the generated value.
- **Stream positions.** One seed, one pass, no gaps: Q5 takes uniforms 0–697; Q7 the next 1,078
  32-bit words; Q6, Q8–Q13 uniforms 1,237–6,122 in column order; the 19,544 normal draws
  (3 latent scores + 25 items, × 698) the next 24,838 uniforms; Q18 and Q19_1–Q19_8 uniforms
  30,961–37,242.
- **Derived and constant columns.** No column is computed from another, except that the age range
  depends on Q5. Q1–Q4 are 1 and Q17 is 4 in every row; the program writes them without a draw.
- The paper does not say that any value was simulated.

To run it and compare its output with the published file, see "How to reproduce".

## Published vs generated values

First and last rows of 10 of the 48 columns; `compare.csv` has every cell. "gen." is the
generated value as the program writes it (Likert items rounded and clipped).

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2">Q5</th><th colspan="2">Q7</th><th colspan="2">Q6</th><th colspan="2">Q8</th><th colspan="2">Q13</th><th colspan="2">Q14_1</th><th colspan="2">Q14_5</th><th colspan="2">Q15_1</th><th colspan="2">Q16_1</th><th colspan="2">Q19_1</th></tr>
<tr><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th><th>pub.</th><th>gen.</th></tr>
<tr><td>2</td><td>1</td><td>1</td><td>20</td><td>20</td><td>2</td><td>2</td><td>5</td><td>5</td><td>4</td><td>4</td><td>4.0</td><td>4.0</td><td>3.0</td><td>3.0</td><td>4.0</td><td>4.0</td><td>4.0</td><td>4.0</td><td>0</td><td>0</td></tr>
<tr><td>3</td><td>3</td><td>3</td><td>29</td><td>29</td><td>2</td><td>2</td><td>2</td><td>2</td><td>5</td><td>5</td><td>5.0</td><td>5.0</td><td>1.0</td><td>1.0</td><td>1.0</td><td>1.0</td><td>4.0</td><td>4.0</td><td>0</td><td>0</td></tr>
<tr><td>4</td><td>1</td><td>1</td><td>22</td><td>22</td><td>1</td><td>1</td><td>5</td><td>5</td><td>3</td><td>3</td><td>4.0</td><td>4.0</td><td>3.0</td><td>3.0</td><td>1.0</td><td>1.0</td><td>3.0</td><td>3.0</td><td>0</td><td>0</td></tr>
<tr><td colspan="21">rows 5-696 in compare.csv</td></tr>
<tr><td>697</td><td>1</td><td>1</td><td>21</td><td>21</td><td>2</td><td>2</td><td>4</td><td>4</td><td>2</td><td>2</td><td>3.0</td><td>3.0</td><td>4.0</td><td>4.0</td><td>4.0</td><td>4.0</td><td>2.0</td><td>2.0</td><td>0</td><td>0</td></tr>
<tr><td>698</td><td>1</td><td>1</td><td>19</td><td>19</td><td>2</td><td>2</td><td>4</td><td>4</td><td>3</td><td>3</td><td>3.0</td><td>3.0</td><td>1.0</td><td>1.0</td><td>3.0</td><td>3.0</td><td>5.0</td><td>5.0</td><td>0</td><td>0</td></tr>
<tr><td>699</td><td>1</td><td>1</td><td>21</td><td>21</td><td>2</td><td>2</td><td>1</td><td>1</td><td>1</td><td>1</td><td>5.0</td><td>5.0</td><td>2.0</td><td>2.0</td><td>4.0</td><td>4.0</td><td>4.0</td><td>4.0</td><td>1</td><td>1</td></tr>
</table>

## Figure 3 compared with the supplementary datasets

Figure 3 shows "the means and 95% confidence intervals of the Shanghai and Kazakhstan samples on
PET, IM, and LE" (Section 4.2). `make_overlays.py` reads the markers and error-bar caps off the
published image, with the axis calibrated on its 3.0 and 3.8 gridlines (1 pixel = 0.002), and
recomputes each mean and t-based 95% CI from the files (`figure_comparison.csv`).

| panel | plotted | from the file | agree (mean and both CI ends, ±0.006) | largest difference |
|---|---|---|---|---|
| Shanghai PET, IM, LE | 3 means with CIs | `Dataset_1_Shanghai.csv` (reproduced) | 3 of 3 | 0.0055 |
| Kazakhstan PET, IM, LE | 3 means with CIs | `Dataset_2_Kazakhstan.csv` (not reproduced) | 3 of 3 | 0.0033 |

- The Shanghai markers plot the generated file's composite means (3.514, 3.564, 3.632) and CIs.
- The Kazakhstan markers plot the second file's means (3.378, 3.519, 3.614) and CIs.

## Figure overlays

Red: mean and 95% CI recomputed from `Dataset_1_Shanghai.csv`, the file `replay.py` reproduces;
blue: the same from `Dataset_2_Kazakhstan.csv`; a short black dash across each published marker
marks the file's mean. Both are drawn beside the published markers, at the file's values.

![Fig. 3: published, and with the Dataset_1_Shanghai.csv values drawn on top](overlays/figure_3_overlay.png)

Fig. 3 of Zhou et al. 2026 (CC BY 4.0), with the Dataset_1_Shanghai.csv values drawn on top.

## Supporting observations (`python checks.py`)

1. **Table 1** (demographics): all 40 counts, 20 for Shanghai and 20 for Kazakhstan, equal the
   counts in the two files, and age is 21.4 (3.2) and 21.4 (3.4), range 18–34, as printed.
2. **Table 2**: Cronbach's α from the files is 0.783 / 0.829 / 0.832 (Shanghai),
   0.800 / 0.794 / 0.820 (Kazakhstan) and 0.793 / 0.814 / 0.827 (both files), as printed.
3. **Table 5 and Section 4.2**: all nine means and SDs, and the three t, p and d values, equal
   the values from the files (Shanghai PET 3.514 (0.617), IM 3.564 (0.660), LE 3.632 (0.617)).
4. **Table 4**: the pooled correlations are 0.371, 0.425 and 0.398, as printed.
5. **Tables 6 and 7, Figure 5**: OLS on the composite scores gives every printed path, SE, R² and
   standardized β for Shanghai (a 0.398 (0.038), b 0.268, c′ 0.320, c 0.427, ab 0.107), for
   Kazakhstan, and for the pooled sample (a 0.369, b 0.267, c′ 0.307, c 0.405, ab 0.098).
6. **Table 8** (gender): every Shanghai, Kazakhstan and pooled M (SD), t and d equals the file
   values, and every p but one: Kazakhstan IM p is 0.27349 from the file and printed as 0.274.
7. **Table 9** (educational level): the paper groups by Q8, year of study (1–4 vs 5–7), which gives
   524 / 174 in the Shanghai file and every printed M (SD) and t; the Shanghai LE p is 0.07848
   from the file and printed as 0.079. Table 1's study status comes from Q5 (522 / 137 / 39).
8. **Q5 and Q8 disagree** in 258 of 698 Shanghai rows (and 215 of 611 Kazakhstan rows): a
   respondent coded undergraduate in Q5 has a Master's or doctoral year in Q8, or the reverse. In
   the program the two columns are independent `choice` draws.
9. **Age**: in the Shanghai file the three study-status groups have ages 18–22, 22–27 and 26–34,
   each age occurring about equally often within its group; the Kazakhstan file has the same
   three ranges.
10. **Skewness**: Section 4.1.1 says "absolute value of skewness < 0.25, absolute value of
    kurtosis < 0.35". In the Shanghai file LE has skewness −0.351 and IM kurtosis −0.374; in the
    Kazakhstan file LE has kurtosis −0.451. The pooled values are within the stated bounds.
11. Constant columns: Q1–Q3 = 1 and Q17 = 4 in both files, Q4 = 1 (Shanghai) and 2 (Kazakhstan).

## Not explained

- **`Dataset_2_Kazakhstan.csv`** (611 rows × 48 columns). It has the Shanghai file's layout, the
  same three age ranges by study status (observation 9) and the same constant columns, and it
  gives every Kazakhstan statistic in the article. No generator was found for it. The search
  (`screen/search_kazakhstan_common_seeds.py`, output in `screen/`) tested columns Q5, Q9 and Q6
  as contiguous `choice` draws from each of the 1,105 seeds in `screen/seeds_tested.txt`, for
  NumPy `RandomState`, NumPy `default_rng` and Python `random`, at every start position in the
  first 60,000 uniforms; it finds the Shanghai file at seed 42 as a positive control and found
  nothing for the Kazakhstan file. `screen/search_kazakhstan_seed_range.py` found no NumPy seed
  in 0–199,999 (`RandomState`) or 0–29,999 (`default_rng`) whose first draws give Q5. The file
  may come from a seed or generator outside these, from a program that reorders rows, or from
  another source.
- The Likert constants (for example 3.72 for LE) are the round values that reproduce every cell;
  other nearby constants may also do so.

## Open checks

- A seed search for `Dataset_2_Kazakhstan.csv` over more seeds, generators and row orders (the
  detector's GPU screen was not run on it).
- Neither file contains the 22 Shanghai and 19 Kazakhstan records the paper says were removed
  in data cleaning; no earlier version of the work (preprint or thesis) was looked for beyond
  the article's own files.
- Table 3 (multi-group CFA) and the CFA fit indices were not recomputed.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## Related reproductions

- [Frontiers-in-Psychology-2026-PMC12953139-10.3389--fpsyg.2026.1781942-expatriate-faculty-survey](https://github.com/Metascience-Observatory-Reproductions/Frontiers-in-Psychology-2026-PMC12953139-10.3389--fpsyg.2026.1781942-expatriate-faculty-survey):
  Wang C, Duisenbayev AK, Zhou Z. "Cultural adaptation, perceived incentives, and job satisfaction
  of expatriate faculty: an empirical study of China and Kazakhstan." *Frontiers in Psychology*
  2026; 17: 1781942. Shared author: Zhan Zhou (Faculty of Philosophy and Political Science,
  Al-Farabi Kazakh National University, in both papers). Its supplementary survey dataset is
  reproduced by NumPy's legacy generator with seed 888, also with `choice()` demographics and
  latent-score Likert items.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- `np.random.choice(codes, n, p)` uses one uniform per row and returns the code whose cumulative
  probability interval holds it, so each coded column is a block of 698 consecutive uniforms.
  The screen matched five blocks (two in Q8, and Q11, Q12, Q13) with a linear map of the uniforms,
  which equal-width bins only approximate; the replay kit below therefore reproduces 2,172 of its
  2,337 claimed cells, while `choice` with the probabilities above reproduces all of them.
- `randint(low, high)` for a single value uses masked rejection sampling on 32-bit words; the 698
  age draws used 1,078 words (539 doubles' worth), leaving the stream aligned for Q6.
- `normal` uses the polar method on pairs of uniforms, caching the second value; 19,544 normals
  (an even number) consumed 24,838 uniforms, positions 6,123–30,960.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | , column 'Q13' | `np.random.seed(42)`, then `2.25 + 2.5 * np.random.random_sample(6122)` | `rng(42)`, then `2.25 + 2.5 * rand(6122, 1)` | 5425–6121 | 685 of 685 |
| F1B2 | , column 'Q11' | `np.random.seed(42)`, then `1.041427771432399 + 4.664165065705374 * np.random.random_sample(4726)` | `rng(42)`, then `1.041427771432399 + 4.664165065705374 * rand(4726, 1)` | 4029–4725 | 598 of 669 |
| F1B3 | , column 'Q12' | `np.random.seed(42)`, then `0.769865153599602 + 4.459224324007816 * np.random.random_sample(5425)` | `rng(42)`, then `0.769865153599602 + 4.459224324007816 * rand(5425, 1)` | 4727–5424 | 585 of 620 |
| F1B4 | , column 'Q8' | `np.random.seed(42)`, then `0.08812613587709668 + 6.112717189799968 * np.random.random_sample(2227)` | `rng(42)`, then `0.08812613587709668 + 6.112717189799968 * rand(2227, 1)` | 1953–2226 | 203 of 249 |
| F1B5 | , column 'Q8' | `np.random.seed(42)`, then `0.1480156833095388 + 5.945658473111759 * np.random.random_sample(2633)` | `rng(42)`, then `0.1480156833095388 + 5.945658473111759 * rand(2633, 1)` | 2507–2632 | 101 of 114 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `Dataset_1_Shanghai.csv` | the published Shanghai file, copied unchanged from `Data_Sheet_1.zip` |
| `Dataset_2_Kazakhstan.csv` | the published Kazakhstan file, copied unchanged from `Data_Sheet_1.zip` |
| `replay.py` | regenerates the Shanghai file from seed 42 and compares every cell; writes `compare.csv` |
| `compare.csv` | published, generated and difference for every Shanghai cell |
| `checks.py` | recomputes the article's statistics from both files |
| `make_overlays.py` | Figure 3 comparison; writes `figure_comparison.csv` and `overlays/figure_3_overlay.png` (needs `sources/fpsyg-17-2005404-g003.webp` from the PMC Open Access bucket) |
| `figure_comparison.csv` | Figure 3 means and CIs read from the image and recomputed from the files |
| `overlays/figure_3_overlay.png` | Figure 3 as published, and with the files' values drawn on top |
| `screen/` | the Kazakhstan seed searches, the seed list and their outputs |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python make_overlays.py
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "The author(s) declared that financial support was not received for this work and/or its publication."
