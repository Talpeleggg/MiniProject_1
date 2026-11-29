# AI_USAGE.md

Mini Project 1, three students. Part 1 (Shahar): Q1 A models and Q1 C validation, Q1 interpretation, Q2 E report. Part 2 (Tal): Q1 B and D, Q2 A and B. Part 3 (Ohad): Q2 C and D. Each student worked with their own Claude Code session. The detailed logs of the three sessions are in the appendices at the end of this file. Section 9 was written by the students themselves (in Hebrew), and translated into English with AI help for this submission; the translation is a faithful rendering of their words.

## 1. AI tools used

| Student | Tool | Used for |
|---|---|---|
| Shahar (Part 1) | Claude Code (desktop app), model Claude Opus 5.5 | models and validation code for Q1, the Q1 interpretation, the Q2 report, the Q1 notebook text |
| Tal (Part 2) | Claude Code (desktop app), model Claude Sonnet 5.5 | reading the assignment and the dataset, translating the instructions into Hebrew, the decision board, the statistics functions of Q1 B and D, the data audit and cleaning of Q2 A and B, two neutral reviews of the whole project, and assembling the two final notebooks |
| Ohad (Part 3) | Claude Code (desktop app); the model version was not recorded in the log | the analysis code and text of Q2 C and D |

No other AI tool was used. Claude was also used to read the assignment PDF, to build an interactive decision board (see section 2) and to translate the instructions into Hebrew for the students.

## 2. How decisions were made

All three students wanted full control over the analysis choices. The working rule was: **the AI proposes, the student decides, before every task and every analytical decision.** To support this, Claude built an interactive decision board (about 56 decisions, each with options, scientific or statistical background, and one recommended option with a reason). Nothing on the board was pre-selected: a decision exists only after a student chose. The reasoning of each decision is written in the text cells of the notebooks. The decision codes (for example `b_thr`, `g_test`) that appear in the logs refer to this board; they are removed from the notebooks.

## 3. Tasks delegated to the AI

| Area | What the AI did | What the students did |
|---|---|---|
| Instructions and data | Extracted the text of the assignment PDF, profiled the CSV, translated the instructions to Hebrew, proposed a split into 12 tasks and a three-way division of the work (36 / 32 / 35 points) | Approved the plan and the division, chose the environment |
| Q1 A models, C validation (Part 1) | Wrote the Gamma renewal models, the burst model, the validation checks and the interpretation chapter | Chose parameters and the set of checks; rejected a proposal to drop two checks; decided to fix the model after a check failed (burn-in) |
| Q1 B and D (Part 2) | Wrote the statistics functions, the figures, the 1,000-realization study and the classification rule | Chose every statistic, figure and threshold on the decision board (for example the 8 ms short-interval threshold, 10 of 12 figures) |
| Q2 A and B (Part 2) | Wrote the audit, the cleaning functions (`clean`, `load_clean`) and their validation | Chose the cleaning decisions (for example merge only true aliases, `Storage_type` as a combination label, 1 TB = 1000 GB, add `CPU_family`) |
| Q2 C and D (Part 3) | Wrote the three analytical questions, the OLS and bootstrap helpers, the outlier diagnostics, figures and interpretation drafts | Chose the questions, the compared groups, the controls and how to treat outliers; suggested the two-panel SSD figure |
| Q2 E report (Part 1) | Wrote the report as code that builds its own sentences from the analysis results | Asked that the text update itself when the data change |
| Final assembly (Part 2 session) | Merged the part notebooks into the two final notebooks, ran both from scratch, scanned for Hebrew and internal wording, drafted the README, started two independent reviewer agents (a row-by-row check of the cleaned table and a critical review of the 18 figures) and fixed what they found | Decided what to fix |

The interpretation texts in the notebooks were drafted by the AI from the printed results. The students are responsible for being able to explain them. Every number in them was compared with the notebook output, by hand or with a script (see the logs).

## 4. Examples of important code and suggestions produced by AI

- **Gamma renewal neurons.** Interval = 2 ms refractory period + Gamma(k) with the scale chosen so that the mean is always 100 ms; k = 400 gives the regular neuron and k = 1 the Poisson-like one. Verified by the CV scan against theory (CV = 0.98 / sqrt(k)), a KS test per realization, and a 20,000-run rate check.
- **Bursting neuron.** Burst size 2 + Poisson(2), intra-burst interval 2 ms + Gamma (mean 5 ms), quiet period 50 ms + Gamma(k = 4) with mean 385 ms so that the mean rate stays 10 Hz. Verified by a check that bursts never merge (no interval between 20 and 50 ms), and by a bimodal log-scale interval histogram.
- **Statistics functions** (`isi`, `cv`, `lv`, serial correlation, Fano factor, short-interval fraction) with hand-computed test cases and `nan` for undefined cases.
- **Storage parser.** A regular expression for the `Memory` text that returns the drive types and the total capacity, plus an independent second computation (splitting on `+`) that gives identical capacity on all 1,275 rows.
- **OLS, bootstrap, Holm, rank-biserial, leverage and Cook's distance** written with `numpy` because `statsmodels` is not in `requirements.txt`; each is tested on inputs with known answers (for example y = 1 + 2x, hand-computed Holm values, leverage 0.6, 0.3, 0.2, 0.3, 0.6).
- **Self-updating report text** (Q2 E): every sentence with numbers is built by code from the analysis results, with `assert`s for claims that a rule cannot rephrase.

## 5. How the output of the AI was verified

1. Every number in the text comes from code in the notebook, not from the AI's wording.
2. Every simulation has explicit checks that it implements the intended model, not only that the code runs (Q1 C). Some checks were confirmed to be able to fail (the regularity test rejects the irregular neuron; a bursting model without the 50 ms quiet period fails the burst check).
3. Every data transformation has a cross-tabulation of raw against clean, `assert`s, an independent second computation where possible, and a spot check of 15 random rows (Q2 B).
4. Functions are tested on inputs whose answer is known before they are trusted on the data.
5. Both final notebooks were run from the beginning to the end in clean folders, and again in a fresh virtual environment built only from `requirements.txt`.
6. A separate reviewer agent, which received none of our earlier conclusions, compared 251 raw rows with the cleaned table and recomputed nine new columns for all 1,275 rows with different code. It found no errors. A second reviewer agent looked at all 18 figures with a visualization checklist; its main findings were fixed (for example a truncated accuracy axis, a threshold that was not marked, inconsistent colours).
7. The students must be able to explain every function. What cannot be explained is rewritten or removed.

## 6. What the AI got wrong, and what we did

| What | How it was found | What we did |
|---|---|---|
| The first Q1 simulations started every neuron at a random time inside its first interval; for the irregular neuron this added about half a spike to every recording (10.1 Hz at 5 s, 11 Hz at 0.5 s) | The recording-duration check failed | Fixed the model with a 2 s burn-in (9.99 Hz over 20,000 runs) instead of only documenting the problem |
| A claim written before any code was run: the CV of the bursting neuron is about 1.6 | Simulation gave 1.85 to 1.9 | The claim was dropped; the numbers in the notebook come from code |
| A test in Q2 B expected `Flash Storage + HDD` but the parser returned `HDD + Flash Storage` because it uses a fixed order | The test failed | The test was wrong, not the function; the test was changed and the fixed order kept |
| A test of the Holm correction had a wrong hand-written expectation (0.9 instead of 1.0) | The test failed | The function was checked against the definition; the test was corrected |
| Fano-factor check written on stand-in neurons (bursting Fano above 2 for every window) before the real model existed | Failed on the real model | See section 9, Tal |
| A code error silently skipped the confidence intervals in the first brand figure; other figures had overlapping labels, hidden legends or a misleading truncated axis | Looking at the figures | Fixed; a figure review was added at the end |
| The first plan for Q1 B used measures that were not the ones chosen on the board (an extra CV2, wrong window range) | Comparison with the board | Code changed to the board, CV2 removed |
| `np.arange(0, 10, 0.1)` as a "perfectly regular" neuron gave a number instead of `nan` for the serial correlation because of rounding | A test | The function was changed so that a tiny variance counts as zero |

## 7. Known limits of what was verified

- The parameters of the neuron models are our choice and are not fitted to recorded data.
- The dataset has no documentation, so we cannot say when or where the prices were collected, and we cannot check that the models exist on the market.
- The colour-blind safety of the figure colours was judged but not computed.
- A reviewer agent's knowledge of real hardware (for example which AMD graphics are integrated) is not evidence from the data.
- The statements about two suspicious Alienware 17 rows are hypotheses; no external source was checked.

## 8. Early work before the code (chronological incident log)

| # | Event | Result |
|---|---|---|
| 1 | The PDF could not be displayed (`pdftoppm` missing) | Switched to extracting the text with PyMuPDF |
| 2 | The first text extraction crashed with an encoding error after printing most of the text | Re-extracted to a UTF-8 file and read the missing end; the first output had been truncated |
| 3 | `pandas` was not installed | The CSV was first inspected with the standard library, then a virtual environment was created |
| 4 | Installing the packages took over ten minutes (OneDrive folder, new Python 3.14) | Verified by import: numpy 2.5.4, pandas 3.1.1, scipy 1.18.1 |
| 5 | One interactive question failed (malformed JSON) | Resent; no effect on the data |
| 6 | The dataset has no documentation | The dataset section of the translated instructions is a description by the AI from a first look, not a translation, and is marked so |
| 7 | The assignment names `laptop-price-dataset.csv`, the file is `laptop_price_dataset .csv` (with a space) | A copy without the space is in `data/`; the raw file is never modified |
| 8 | The board moved from a single save file to one document per decision (so three people do not overwrite each other) | Tested syntactically and by a link check; shared saving between several users was not tested in practice |
| 9 | A bug of the AI in one view of the board: the page crashed. It had been checked syntactically only, not in a browser | The student noticed. Every board change is now tested in a local browser |
| 10 | The working method changed to direct pushes to `main` without a reviewer | The risk we saw: code nobody understood could reach the submission. We added final checks (a manual pass, and the reviews described in section 5) |
| 11 | Comments of the students on the board (explanations of concepts, where the instructions ask for documentation) | Answered in the comment threads; the decision on where reasoning is written was reworded |
| 12 | Pinning exact versions in `requirements.txt` | Versions were read from the installed environment; `pip install --dry-run` and `pip check` were clean. At the end the packages were installed from scratch in a new environment, `pip check` was clean and both notebooks ran without errors |
| 13 | Explanation documents for the 56 decisions (local, not in git) | Numbers in them about neuron behaviour were back-of-the-envelope estimates, later checked in code (the one that was wrong is in section 6) |

## 9. An assumption, mistake or suggestion that we challenged, changed or verified independently

Written by the students in Hebrew. Translated into English with AI help.

### 9.1 Tal (Part 2): the Fano-factor check

At first the AI wrote the checks of the Fano-factor curve on a basic (stand-in) neuron model, before Shahar sent her model. It could not predict what her model would look like. It set in the check that the Fano factor of the bursting neuron must be above 2 for all window sizes, and this number was calibrated on the stand-in model and not on the real one.

When we ran the code on Shahar's model, the check failed. The Fano factor of the bursting neuron fell from 3.4 in a window of 50 milliseconds to 1.1 in a window of one second.

The easy solution was to lower the number 2 so that the check would pass, or to change the model so that it fits the check. I decided not to do that, and not to change things by hand to get nice results. First I wanted to understand why it happens.

It turned out that in Shahar's model there is a minimal quiet period between bursts, so the bursts arrive at an almost constant pace. In a short window one can catch a burst or miss it, so the Fano factor is high. In a long window about the same number of bursts enters each time, so the Fano factor is low. We checked this in a simulation of 200 seconds: the Fano factor was 3.4 in a window of 50 milliseconds, 2.2 in a window of 250 milliseconds and 1.1 in a window of one second. When the bursts started at completely random times, the Fano factor stayed high in all windows (between 3.3 and 3.6). That is, the model is right and the check was wrong. We fixed the check: above 2 up to a window of 250 milliseconds, and above 1 in all windows.

I learned from this not to treat the suggestions of the AI as obvious. Like me, who investigates and sometimes errs, it too can make inaccurate assumptions. It is like another person, and one should be critical of it too.

*(The Fano curve in the final notebook is the mean of 30 recordings of 200 seconds and reaches about 1.4 at one second; the numbers above are from the single simulation described here.)*

### 9.2 Shahar (Part 1)

**Example 1: the report text.**
- The AI suggested writing the report as fixed text, with a check that warns when a number changes; but when the data change, the text itself does not change.
- What bothered me: if something changes, nothing in the text changes and it stays exactly the same, so the text can become wrong after the data change.
- I suggested making the text change dynamically.
- The result is code that changes dynamically and prints the text according to the results of the analysis.
- The AI suggested a warning that pops up a note when the analysis changes, but that was not enough for me: I wanted the text to change dynamically and work by itself.

**Example 2: the number of checks.**
- The AI suggested a long list of checks, 9 checks on the board, more than required, and a long implementation.
- What bothered me: it suggested things that might be unnecessary and add no value.
- I suggested sticking to the requirements of the assignment and not overloading the code.
- The result: three main checks marked at the top of the notebook, one of each type the assignment requires. All the others are defined as supporting checks, and one unnecessary check was deleted.
- The AI suggested dropping the KS test and the zero/single-spike check as well. Here I stopped it and asked whether these were important; that is, it wanted to cut important things too, so I kept the KS test.

### 9.3 Ohad (Part 3): two Alienware 17 rows

In section D we checked physical fit (weight against screen size and type), and 31 laptops were flagged. Two of them (both of the Alienware 17 model) did not match the other rows of the same model:

1. A 15.6 inch screen (in the 13 other rows of Alienware 17 the screen is 17.3 inches).
2. Type Notebook, while all the other rows of the model are Gaming.

Claude marked the two rows as strange and remarked that we had not checked where they came from. Following this I suspected that the anomalies are the result of wrong filtering in the cleaning that Tal did at the early stage, or that it is simply an error in the original data. I also asked whether the anomalies matter for the final result.

What I actually found:

1. Tal checked five physical plausibility rules (which flagged only one laptop) and also the agreement between the specification written in the model name and the columns: the RAM matched in 151 of 151 rows, and the storage in 148 of 151 (the three exceptions are the difference between 1,008 GB and 1 TB). But she did not check the screen size or the type against the model name. The rule "small screen and heavy" is limited to 13.3 inches and below, so 15.6 did not trigger it. This explains why it was not caught, but not where the error came from.

To verify that the source of the error is not Tal, I asked Claude to compare the two rows in the raw file with the clean table, and I checked myself in the tables (rows 458 and 760 in the CSV) and the values came out identical. The cleaning keeps the 15 original columns as they are and does not delete rows, so this is not a result of the cleaning.

Finally, my hypothesis is that the error is in the original data (in the screen size or in the type label), but I did not verify it against an external source.

---

# Appendix: detailed logs of the three sessions

The three logs below are the working logs kept during the project, copied without changes except for formatting. They use the decision codes of the board (section 2).

## Appendix A. Log of Part 1 (Shahar)

**Tool:** Claude Code (Claude Opus 5.5), desktop app. Work started in a local folder (no access to this repository yet) and was moved here on 28.11.

### Entries

| Date | Task | What the AI did | What the student decided / changed | How it was verified |
|---|---|---|---|---|
| 27.11 | `t_setup` | Local venv, pinned `requirements.txt`, folders | – | All packages import; a seeded random draw runs |
| 27.11 | `t_q1a` regular neuron | Gamma renewal process: ISI = 2 ms + Gamma(k = 400), mean 100 ms; `SeedSequence.spawn` seeds; `assert` validation | Asked for the first, dense version to be rewritten in short numbered sections with Decision / Why text and a comment on every line; then edited the comments herself | 50 spikes (≈50 expected), mean ISI 100.2 ms, CV 0.046 vs theory 0.049 |
| 27.11 | `t_q1a` irregular neuron | Same building blocks with k = 1 (exponential ISIs) | – | One run gave only 37 spikes. Checked it is not a bug: 5000 runs gave mean 50.7 spikes (SD 7.0), 2.7 % of runs had ≤ 37 |
| 27.11 | `t_q1a` bursting neuron | Burst-by-burst loop: n = 2 + Poisson(2) spikes, intra-burst ISI 2 ms + Gamma (mean 5 ms, CV 0.2), quiet period 50 ms + Gamma(k = 4), mean 385 ms so the rate stays 10 Hz | – | Tested on a copy first. Log-axis ISI histogram bimodal (~5 ms and ~400 ms, empty gap). 2000 runs: mean 50.3 spikes, mean CV 1.90 |
| 27.11 | `t_q1a` parameter table + combined raster | Table (deterministic / stochastic), raster of the 3 neurons with fixed colours, PNG 200 dpi | The first zoom panel (first 1 s) still showed each burst as one thick line; changed to a 100 ms window around the first burst | PNG written; the burst's individual spikes are visible |
| 28.11 | `t_q1c` temporal checks + reproducibility | 1000 realizations per neuron, criteria written before running, summary table | – | All pass. Checked that the checks can fail: the regularity test rejects the irregular neuron (85 % of ISIs outside 80–120 ms); a bursting model without the 50 ms minimum quiet period gives 21 ISIs in the 20–50 ms zone, so check C2.3 fails |
| 28.11 | `t_q1c` choice of checks | Proposed dropping the KS test and the zero/one-spike check to save time | Did not accept: kept KS (the only check of the distribution's shape, not just mean and CV) and folded zero/one spikes into the duration edge case. One redundant check removed | – |
| 28.11 | `t_q1c` statistical + edge-case checks | k scan (CV ∝ 1/√k), KS per realization, recording duration 10 ms – 500 s | Three main checks marked at the top of Q1 C (temporal C2.2, statistical C4.1, edge case C5) | k scan passes for all 5 k. Pooling all ISIs into one KS test fails (p = 7e-7) because the 5 s window shortens measured ISIs; KS per realization passes. The duration check **failed** at 5 s (10.16 Hz) – see next row |
| 28.11 | `t_q1a` burn-in fix (changes decision `a_start`) | Found the cause: a first spike uniform in [0, 100 ms) is right for the regular neuron but too early on average for the irregular one (+0.5 spike per recording: 10.10 Hz at 5 s, 10.99 Hz at 0.5 s, 20 000 runs). Proposed a 2 s burn-in | Chose to fix the model rather than only document it | With burn-in: 9.99 Hz (20 000 runs); all 20 checks pass, 10.01 Hz at 5 s |
| 28.11 | Move to this repository | Functions moved to `q1_models.py` with the contract signatures (`make_rngs(seed, n)`, `simulate_*(T, rng, rate_hz=...)`); the two local notebooks merged into `Q1_part1_models_validation.ipynb` | – | New module gives spike trains identical to the old notebook code (4 durations × 200 seeds × 3 neurons); the merged notebook runs from scratch, 20 / 20 checks pass with the same numbers |
| 28.11 | Contract test with Part 2 | Ran `Q1_part2_analysis.ipynb` on a copy of the repository | – | It switches to "Part 1's simulation" and runs, except one sanity check in Part 2's cell 16: `np.all(curves["Bursting"] > 2)`. Our bursting neuron's Fano factor falls from ~3.3 (50 ms window) to ~1.2–1.5 (1 s), because burst onsets are quasi-regular (decision `a_bo`, k = 4). The stand-in had Poisson onsets. Reported to Part 2; Part 2's file not edited |
| 28.11 | `t_q1int` Q1 interpretation (decision `d_report`) | Drafted the interpretation chapter (6 short parts: assumptions, rate alone, what distinguishes, variability, how to tell apart from observations, trustworthiness and limits) and a code cell that computes the numbers it quotes | – | Before writing, ran Part 2's notebook on the real models (on a copy): CV 0.05 / 0.95 / 1.89, its threshold rule 100 % correct on 3,000 new 5 s runs. Every number in the text matches the table computed in the notebook; notebook runs from scratch, 20 / 20 checks pass |
| 28.11 | `t_q2e` Q2 report (decisions `r_form`, `r_struct`, `r_lim`, `g_verify`) | First proposed typing the report as text with an `assert` to warn when numbers change | **Asked for the text to update itself instead.** The AI then wrote every paragraph with numbers as code that builds the text from Part 3's results (`IPython.display.Markdown`), with wording chosen by rules (e.g. "clear premium" only if the whole interval is above 1) and `assert`s for claims a rule cannot rephrase; an explanation of this choice is at the top of the report. Summary, 4 findings (observed / supported / cannot conclude, with figures), limitations, README draft | Ran Part 3's notebook on a copy and read its result tables before writing. Report runs from scratch with no errors. Helper functions tested on known inputs. One generated sentence was wrong at first: the "small groups" list showed only 2 GB, because it read the table where 24/32/64 GB were already merged; changed to the original RAM-level table |

## Appendix B. Log of Part 2 (Tal)

### 2026-11-20, task `t_q2a` (Q2 A, data audit), step 1

- **What the AI did:** wrote `load_raw()` in `q2_clean.py` and the first sections of `Q2_part2_cleaning.ipynb`: setup, the definition of a row, and the variables table.
- **Decisions applied (chosen on the board):** `q_data`, `q_dups`, `q_issues`, `q_audit`, `g_lang`, `g_nb`.
- **What the student decided:** all the Q2 A decisions on the board, before any code was written. The student reads each step before the next one is added.
- **How it was verified:** the notebook was executed from a temporary copy. The numbers in the variables table (1,275 rows, 15 columns, no missing values, number of different values per column) match the numbers computed earlier with a separate script (standard `csv` module and pandas).
- **What went wrong or was fixed:** the first version of the variables table sorted the columns alphabetically instead of keeping the file order. Fixed with `reindex(raw.columns)`.
- **Not verified yet:** a run of the whole notebook in a clean environment (planned for integration).
- **Hebrew helper comments (requested by the student):** every code cell and `q2_clean.py` now has comments in Hebrew on lines that start with `# HE:`, to help the team understand the code. They must be removed before submission: `parts/strip_he_comments.py` deletes them automatically. It was tested on a scratch copy (33 lines removed, 0 left, the stripped notebook still runs). Added as the final check `f_he` on the board.

### 2026-11-20, task `t_q2a` (Q2 A, data audit), step 2

- **What the AI did:** added sections 3 (data types) and 4 (missing values and duplicates) to `Q2_part2_cleaning.ipynb`, with Hebrew helper comments (`# HE:`).
- **Decisions applied:** `q_audit` (data types, missing values), `q_dups` (keep and document near-duplicates).
- **How it was verified:** executed a temporary copy. The count of near-duplicate rows (48) matches the independent check done earlier with a separate script. All numbers quoted in the markdown cells were copied from the executed output.
- **Observation to check by the student:** the 208 two-drive `Memory` strings are exactly the 208 strings with a double space; confirm this when writing the parser in Q2 B.
- **Not verified yet:** why the prices differ inside a near-duplicate pair (unknown, stated as such).

### 2026-11-20 and 2026-11-21, task `t_q2a` (Q2 A, data audit), step 3

- **What the AI did:** added sections 5 (ranges and units) and 6 (consistency between columns), with Hebrew helper comments (`# HE:`).
- **Decisions applied:** `q_audit` (ranges, units, consistency checks) and `q_issues` (implausible values or models are flagged and examined, not deleted).
- **How it was verified:** executed a temporary copy and copied every number in the markdown from the output. The claim from step 2 (the 208 strings with two drives are exactly the 208 strings with a double space) was checked separately: 208, 208, 208 in both, 0 different.
- **A first draft was wrong:** an exploratory version of the storage check used a faulty parser and reported that no model name matched the storage. It was caught because the result was implausible (0 of 151), and the parser was rewritten. The notebook contains only the corrected version.
- **Observation to check by the student:** the 3 Lenovo B51-80 rows ("1008GB" in the name, "1.0TB Hybrid" in `Memory`) are a unit convention, not a contradiction. Look at them in the data yourself.
- **Not verified:** the plausible ranges are our own assumptions about typical laptops, not taken from a source.

### 2026-11-21, task `t_q2a` (Q2 A, data audit), step 4 (audit complete)

- **What the AI did:** added section 7 (rare categories, the issues register, the audit summary) and fixed a cross-reference in the header table (the register is in section 7, not 6).
- **Decisions applied:** `q_issues` (what we fix and what we only document), `rare` (group rare categories in a helper column, never delete rows), `q_dups`, `q_audit`.
- **How it was verified:** executed a temporary copy; the issues register builds every number from code (f-strings), so no number in the register is typed by hand. The rare-category counts were read from the output (11 of 19 companies below 10 laptops, 51 rows).
- **Not verified:** the threshold of 10 laptops for "rare" is our choice for the audit; the board decision `g_n` uses a different minimum (20) for group comparisons. They answer different questions.
- **Status:** Q2 A is complete. The next task is Q2 B (cleaning), which produces `load_clean()` for Part 3.

### 2026-11-21, task `t_q2b` (Q2 B, cleaning), step B1: operating system

- **What the AI did:** added `clean_opsys()` to `q2_clean.py` and the header and section 1 of Q2 B to `Q2_part2_cleaning.ipynb`, with Hebrew helper comments (`# HE:`).
- **Decision applied:** `os_map` (merge only true aliases, add `OS_family`), and `validate` (cross-tabulation, asserts).
- **How it was verified:** the cross-tabulation shows that exactly the 8 `Mac OS X` rows changed; the asserts check the row count, no new missing values, one clean name per raw name, and that the alias is gone. A small test checks the function on known input and that an unknown operating system is rejected.
- **Not verified yet:** the whole `clean()` and `load_clean()` (steps B2 to B5).

### 2026-11-21, task `t_q2b` (Q2 B, cleaning), step B2: storage

- **What the AI did:** added `parse_memory()` and `parse_memory_series()` to `q2_clean.py`, and section 2 of Q2 B to the notebook (mapping table of all 39 strings, counts, a capacity check in a second way, tests), with Hebrew helper comments.
- **Decisions applied:** `st_type` (canonical combination label), `st_extra` (`Storage_GB_total` with 1 TB = 1000 GB, `has_SSD`), `validate` (capacity in two ways).
- **How it was verified:** the two capacity computations agree for all 1,275 rows; the 39-row mapping table was inspected; the counts agree with the audit (10 Hybrid, 71 Flash Storage, 208 two-drive strings).
- **A mistake of the AI, found by a test:** the first test expected `Flash Storage + HDD`, but the fixed order of the label gives `HDD + Flash Storage`. The test failed, the AI checked, and fixed the test expectation (the function was right). This is a candidate example for section 9 of `AI_USAGE.md`, to be confirmed by the student.
- **Student's choices to confirm:** `Flash Storage` is not counted as an SSD (our reading, see the notebook); 1 TB = 1000 GB (the three Lenovo B51-80 rows show a 1,008 GB convention).
- **Not verified yet:** `clean()` and `load_clean()` (step B5).

### 2026-11-21, task `t_q2b` (Q2 B, cleaning), step B3: screen, CPU, price, GPU

- **What the AI did:** added `screen_pixels`, `has_touchscreen`, `cpu_tier`, `log_price` and `dedicated_gpu` to `q2_clean.py`, and section 3 of Q2 B to the notebook (new columns, counts, validation, tests), with Hebrew helper comments.
- **Decisions applied:** `st_extra` (the five variables), `tr` (log price), `validate`.
- **What the student decided:** before the code was written the student was told that `Dedicated_GPU` is an approximation by company (some AMD cards are integrated graphics) and chose to keep the decision and document the approximation as a limitation.
- **How it was verified:** all asserts pass (no new missing values, same number of rows, positive pixels, `exp(log_price)` equals the price); the counts agree with the audit (188 touchscreens); small tests on known inputs pass, including that an unknown GPU company is rejected; skewness 1.51 falls to -0.18, matching the value computed earlier with another library.
- **Limitations written to the report skeleton:** `Dedicated_GPU` by company; the mixed `Other` processor group; the 1 TB = 1000 GB convention.
- **Not verified yet:** `clean()` and `load_clean()` (step B5).

### 2026-11-21, task `t_q2b` (Q2 B, cleaning), step B4: rare categories and flags

- **What the AI did:** added `group_rare()`, `flag_near_duplicates()` and `flag_suspicious()` to `q2_clean.py`, and section 4 of Q2 B to the notebook, with Hebrew helper comments.
- **Decisions applied:** `rare` (helper columns, no row deleted), `st_type` (rare storage combinations grouped in the analysis only), `q_dups` and `q_issues` (flag, keep).
- **How it was verified:** no row was lost; every kept category in a helper column has at least 10 laptops; the number of rows in `Other` equals the number computed directly without the function; the flags are identical to the independent computations in the audit (`near_dup_mask`, `any_flag`). Tests on small inputs pass, including that a real category called `Other` is rejected.
- **Observation for the student to understand:** after merging `Mac OS X` into `macOS` the rare operating-system labels drop from 3 (18 rows) to 2 (10 rows), so the order of cleaning matters.
- **Not verified yet:** `clean()` and `load_clean()` (step B5).

### 2026-11-21, task `t_q2b` (Q2 B, cleaning), step B5: `clean()` and `load_clean()`

- **What the AI did:** added `clean()`, `load_clean()` and `COLUMN_DICTIONARY` to `q2_clean.py`, and section 5 of Q2 B to the notebook (final validation, 15-row spot check, data dictionary, fresh-process test), with Hebrew helper comments.
- **Decisions applied:** `validate` (all four kinds of check), `st_extra`, `rare`, `q_dups`, `q_issues`.
- **How it was verified:** the function returns exactly the table built step by step (`assert_frame_equal`), the 15 original columns equal the source, the raw table is unchanged, no missing values in the new columns, and `load_clean()` returns (1275, 32) in a fresh Python process. The 15-row spot check was read by the AI and looks consistent.
- **To be done by the student:** repeat the spot check by hand on 2 or 3 of the 15 rows against the file `data/laptop_price_dataset.csv` (the row number in the notebook plus 2 is the line number in the file). This is the main manual check and it is not done by the AI.
- **Status:** Q2 A and Q2 B are complete, and Part 3 can use `load_clean()` from `parts/q2_clean.py`.

### 2026-11-21, task `t_q1b` (Q1 B, analysis), step 1: statistics functions

- **What the AI did:** wrote `isi`, `mean_rate`, `mean_isi`, `cv`, `lv`, `cv2`, `isi_lag1_corr`, `burst_fraction`, `burst_curve`, `window_counts`, `fano`, `fano_curve`, `rate_over_time` in `q1_stats.py`, and tests in `Q1_part2_analysis.ipynb`.
- **Decisions applied (student chose the recommended option for all):** `b_figs`, `b_axis` (log), `b_bin` (100 ms), `b_stats` (all seven), `b_thr` (curve), `b_fano` (curve).
- **How it was verified:** cases computed by hand, a perfectly regular neuron, a random neuron (CV, LV, Fano about 1), and edge cases returning `nan`.
- **What went wrong:** the first test failed because a regular spike train built with `np.arange(0, 10, 0.1)` has rounding noise, so its standard deviation is not exactly 0 and the serial correlation was a number instead of `nan`. The function was changed to treat a tiny variance as zero.
- **Not done yet:** the figures (need the simulation of Part 1) and the comparison of the three neurons.

### 2026-11-21, task `t_q1b` (Q1 B, analysis), step 2: stand-in neurons, raster, ISI histograms

- **What the AI did:** wrote three temporary stand-in generators (regular, random, bursting; 10 Hz) inside the part notebook, marked `STAND-IN`, because Part 1's simulation is not delivered yet; built the raster and the log-axis ISI histograms.
- **Decisions applied:** `b_figs` (raster, histogram), `b_axis` (log), `a_rate` (10 Hz).
- **How it was verified:** the stand-ins give strictly increasing times inside the recording and mean rates between 9.7 and 10.8 Hz (the bursting one is a little above 10: it is only a stand-in); the AI looked at both figures.
- **To replace:** the `STAND-IN` cell with `q1_models.simulate_*` when Part 1 delivers them.

### 2026-11-21, task `t_q1b` (Q1 B, analysis), step 3: rate, return map, threshold curve, Fano curve

- **What the AI did:** added four figures to the part notebook (rate in 100 ms bins, return map, short-interval threshold curve 2 to 30 ms, Fano curve over window sizes 10 ms to 10 s), still on the stand-in neurons.
- **Decisions applied:** `b_bin`, `b_figs`, `b_thr` (curve), `b_fano` (curve).
- **How it was verified:** assertions on the data (regular neuron has 0 short intervals at 10 ms, bursting more than 0.5, random close to the theoretical 0.095; Fano at 1 s below 0.3 for regular, near 1 for random, above 2 for bursting); the AI looked at all four figures.
- **What was changed after looking:** the first return map had axes stretched down to 1e-6 by a few extreme stand-in intervals, so the axes were limited to 1 ms to 3 s.
- **Not done yet:** a comparison figure on shared axes, the diagram of how each neuron is built, the numbers table, and re-running everything on Part 1's simulation.

### 2026-11-25, task `t_q1b` (Q1 B, analysis), step 4: comparison figure and numbers table

- **What the AI did:** before the step, read the student's choices directly from the decision board (collection `dec`) and found three differences from the code: `b_stats` on the board has no CV2 (the AI's chat summary had wrongly said the recommendation included it), `b_axis` bins are 1 ms to 1 s (code had up to 3 s), `b_fano` windows are 50 to 1000 ms (code had 10 ms to 10 s). The student chose to follow the board; the code was corrected. Then added one comparison figure (three ISI distributions on shared axes) and a numbers table for a 5 s and a 200 s recording.
- **Decisions applied:** `b_figs` (comparison figure, table; the construction diagram is postponed because Part 1's model decisions are not made), `b_stats` (six measures, no CV2), `b_axis`, `b_fano`.
- **How it was verified:** table checks (rates within 1 Hz of 10 on 200 s; CV and LV increase from regular to random to bursting; no CV2 column); the AI looked at the figures.
- **What went wrong:** the first comparison figure used `density=True` with log-spaced bins, which inflated the narrow short-interval bins and made the bursting peak look huge; changed to the fraction of intervals per bin. The count of intervals outside 1 ms to 1 s showed that 18% of the stand-in bursting intervals are below 1 ms (no refractory period in the stand-in).
- **Not done yet:** the construction diagram, and re-running on Part 1's simulation.

### 2026-11-25, task `t_q1d` (Q1 D, realizations), step 1: variability between realizations

- **What the AI did:** added a raster of 5 realizations per neuron, 1,000 realizations of 5 s with four properties each, a box plot with all points, and a table of median and 5th to 95th percentile per neuron and property, with a check of whether the three ranges overlap. Still on the stand-in neurons.
- **Decisions applied (read from the board):** `d_n` (5 + 1,000), `d_props` (spike count, CV, LV, short-interval fraction), `d_plot` (box plot with all points).
- **How it was verified:** exactly 1,000 runs per neuron and no `nan`; medians agree with the long-recording table of Q1 B step 4 (CV about 0.2, 1, 2.8); the AI looked at both figures.
- **Not done yet:** classification rule on new simulations (`d_cls`) and accuracy by recording length (`d_dur`).

### 2026-11-25, task `t_q1d` (Q1 D, realizations), step 2: classification rule and recording length

- **What the AI did:** set two thresholds (CV and short-interval fraction) from the 1,000 training runs of step 1, wrote a three-way rule, tested it on 3,000 new runs with other seeds (confusion matrix), and measured accuracy for 1, 2, 5, 10 and 30 s recordings (500 new runs per neuron per length). Still on the stand-in neurons.
- **Decisions applied:** `d_cls` (2-D view + simple threshold rule, evaluated on new simulations), `d_dur` (accuracy by length, one figure).
- **How it was verified:** small tests of the rule on obvious values; test seeds differ from training seeds; 3,000 test rows; the AI looked at both figures.
- **What went wrong:** the 1 s runs crashed the stand-in bursting generator when no burst started (`np.concatenate` of an empty list); the stand-in now returns an empty spike train. The first accuracy figure had its legend over the lines; moved.
- **Caveat recorded in the notebook:** 100% accuracy at 5 s reflects how different the stand-ins are; thresholds and accuracy must be recomputed on Part 1's simulation.

### 2026-11-25, tasks `t_q1b` and `t_q1d`: automatic switch to Part 1's simulation, figure saving

- **What the AI did:** the stand-in cell now checks whether `q1_models.py` contains the four contract functions (`make_rngs`, `simulate_regular`, `simulate_irregular`, `simulate_bursting`). If it does, every cell runs on Part 1's simulation through one function `make_trains(T, seed)`; if not, the stand-ins are used. Added `save_fig()` (decision `g_figs`: PNG, 200 dpi, to `figures/`), called for all 11 figures, which saves only when the data are real, never the stand-ins.
- **How it was verified:** the notebook runs unchanged on the stand-ins (prints the data source, saves nothing). In a separate temporary folder, outside the repository, with a FAKE `q1_models.py` that follows the contract (written by the AI only for this test and then deleted), the whole notebook ran without errors, printed "Part 1's simulation", and saved the 11 PNG files.
- **For Part 1:** the signatures must match the contract in `team_kit/CLAUDE.md` (`make_rngs(seed, n)`, `simulate_*(T, rng, rate_hz=...)`), and `simulate_bursting` must return an empty array when no burst starts in a short recording.
- **Still needed after Part 1 delivers:** re-read every interpretation cell, because all numbers in them come from the stand-ins.


### 2026-11-28, task `t_q1b`: CV2 removed from `q1_stats.py`

- **What the AI did:** at the student's decision, deleted `cv2` from `q1_stats.py` and from the notebook (import, hand-computed test, regular and Poisson tests, edge-case loop, interpretation text, and the "no CV2 column" check). LV stays as the single neighbouring-interval measure.
- **Why:** CV2 and LV both compare neighbouring intervals and give almost the same answer on our constant-rate neurons (Poisson: 1.001 for both). CV2 was never in the numbers table (the board's `b_stats` did not include it), so it was only used in tests.
- **How it was verified:** all code cells of `Q1_part2_analysis.ipynb` run from start to end on the stand-in neurons with every assert passing; no mention of `cv2` remains in the code or notebook.
- **What is not done:** the Hebrew explanation files outside git (`explain_decisions_he.md`, the Claude Docs knowledge doc) may still mention CV2.

- **Rename (2026-11-28):** `isi_lag1_corr` was renamed `next_interval_corr` (the name was unclear to the student) in `q1_stats.py` and the notebook; behaviour unchanged.
- **Rename (2026-11-28):** `burst_fraction` was renamed `short_isi_fraction` (it measures short intervals, not proven bursts); behaviour unchanged.
- **Rename (2026-11-28):** `burst_curve` renamed `short_isi_curve` to match `short_isi_fraction`; behaviour unchanged.

### 2026-11-28, tasks `t_q1b` and `t_q1d`: first run on Part 1's models, one failed check, threshold chosen

- **What the AI did:** ran the whole notebook on Part 1's simulation (`q1_models.py`, delivered today). One check failed: in the Fano curve the bursting neuron had to be above 2 for every window size, but with Part 1's model it falls from 3.3 (50 ms window) to 1.2 (1 s window). That check had been calibrated on the stand-in neurons, whose bursts start at random times. Part 1's bursts have a minimum quiet period, so they arrive at a nearly regular pace and long windows hold a similar number of bursts each time.
- **Decision (student):** the model is right and the check was wrong. The AI did not change the number 2 to make the check pass. The check now states what Part 1's model is expected to do: above 2 for windows up to 250 ms, and above 1 for all windows.
- **Threshold:** from the threshold curve on Part 1's data the student chose 8 ms as the final short-interval threshold (the first point where the bursting neuron is on its plateau, 0.75, while the random neuron is still low, 0.056). The provisional 10 ms was replaced.
- **Rewritten:** all interpretation cells that held stand-in numbers (steps 2, 3, 4, Q1 D steps 1 and 2).
- **How it was verified:** the notebook runs from start to end with every check passing; the AI looked at the figures (histograms, return map, threshold curve, scatter plot) before writing the text.
- **Not done:** the construction diagram, and moving the notebook's helper functions to the top at integration.

### 2026-11-28, task `t_q2b`: new column `CPU_family`

- **What the AI did:** the student pointed at line 691 of the CSV (a Celeron laptop with `CPU_tier` = `Other`) and at line 1247 (`256GB SSD + 1TB HDD` = 1256 GB). The AI explained that neither was a code error: `CPU_tier` is defined as Core i3 / i5 / i7 and everything else is `Other` (203 laptops: Celeron 78, Pentium 30, Atom 13, AMD 60 and others), and 1256 is computed (256 + 1 TB counted as 1000 GB), not written in the file.
- **Decisions (student):** keep `CPU_tier` as it is and add a new column `CPU_family` that splits `Other` (so Part 3, which uses `CPU_tier`, is not broken); keep 1 TB = 1000 GB.
- **What the AI changed:** `cpu_family()` and its rules in `q2_clean.py`, the new column in `clean()` and in `COLUMN_DICTIONARY`, and the notebook `Q2_part2_cleaning.ipynb` (new validation checks, a unit test, and the shape 1275 x 32 became 1275 x 33, 17 new columns became 18).
- **How it was verified:** all code cells of the notebook run; the checks include that `CPU_family` equals `CPU_tier` for every Core i3/i5/i7 row, that the Celeron row from line 691 gets `Celeron`, that no processor is left without a family, and that `clean()` equals the step-by-step table. `load_clean()` returns (1275, 33) in a fresh process.
- **What went wrong:** two mistakes of the AI while editing the notebook were caught by running it (a literal `\n` in a test line, and the old shape check still saying 32).
- **For Part 3:** a column was added; no existing column changed.

### 2026-11-28, task `t_q1b`: step 5, the construction diagram

- **What the AI did:** added step 5 to `Q1_part2_analysis.ipynb` (an intro, one code cell and an interpretation cell): one row per neuron, boxes and arrows, showing the recipe of Part 1's simulation. The numbers are read from the constants in `q1_models.py`, so the diagram follows the code. The student asked for the simplest form.
- **How it was verified:** the cell asserts that the numbers in the diagram give the mean rate of 10 Hz (4 spikes per burst divided by the 400 ms cycle, and cycle = burst length + mean quiet gap 385 ms). The whole notebook runs from start to end and the AI looked at the rendered figure.
- **What went wrong:** a `sed` edit of the notebook file produced invalid JSON once (a real newline inside a string); the next run caught it and it was repaired.
- **Student decision still open:** whether the diagram style is final.

### 2026-11-28, task `t_q1d`: three figures improved after the student ran the notebook herself

- **What happened:** the student ran the notebook and said three figures of Q1 D looked odd, mostly the accuracy by recording length (it looked like one line and it was unclear what it showed).
- **What the AI found and changed:** in that plot all values are about 1.0, so the three lines were drawn on top of each other on a 0 to 1 axis. The axis is now zoomed (97% to 100%, stated in the title), the three lines are shifted slightly sideways, and a note shows that at 1 s 0.3% of the runs had too few spikes. The scatter plot got labels for its three regions and its legend moved out of the way. The box plot got a line explaining the dots, the box and the median.
- **How it was verified:** the whole notebook runs and the AI looked at the three rendered figures. The numbers are unchanged; only the drawing changed.
- **Note:** the student's own run saved the outputs inside the notebook file. Notebooks are stored without outputs, so the outputs must be cleared before committing.

### 2026-11-28, task `t_q1b`: choice of figures (10 of 12)

- **What the AI did:** put all 12 figures of Q1 B and D on one overview image and listed, for each, what it shows and which requirement of the assignment it answers. The AI recommended leaving out two: the per-neuron ISI histograms (the comparison figure shows the same on one axis) and the rate in 100 ms bins (least informative).
- **Decision (student):** 10 figures, without those two.
- **What the AI changed:** removed the two figure cells from `Q1_part2_analysis.ipynb` (the cell that defines the interval bins and counts the intervals outside the range stays, because the comparison figure uses the bins), updated the step 2 and step 3 text, and deleted the two PNG files from `figures/`.
- **How it was verified:** the notebook runs from start to end and produces 10 figures.

### 2026-11-28, task `t_q2d` (Part 3's notebook): figure added at Ohad's request

- **What happened:** Ohad said something small was missing at the end of his notebook. The AI found no marked gap; the only visible one was that section D had no figure. The student asked to add one, after Ohad's agreement.
- **What the AI did:** inserted one markdown cell and one code cell (`q2_outliers_overview.png`: actual price against the price the specification model predicts, and leverage against standardized residual) just before the final interpretation of `Q2_part3_analysis.ipynb`. No existing cell was changed (the diff is 73 added lines, 0 removed).
- **How it was verified:** the notebook ran start to end in a temporary copy and the AI looked at the figure. The first version had a legend hiding three points and overlapping labels; both were fixed.
- **Not done:** the interpretation text of Part 3 does not yet mention the figure; Ohad should decide whether to add a sentence. The PNG is not copied to `figures/` (it is regenerated at integration).

### 2026-11-28, neutral review of both draft notebooks, then text fixes

- **What the AI did:** ran both drafts from scratch in clean temporary folders, re-derived the quoted numbers with separate scripts (Q1 statistics and a broken-model check, Q2 storage parsing, correlations, regression, Mann-Whitney, Tukey fences), looked at the figures, and scanned for Hebrew. Then, at the student's request, fixed the findings in the build script (`_claude_local/build_final.py`, local only) and in `parts/strip_he_comments.py`; no notebook in `parts/` was edited.
- **Found and fixed:** (1) the Hebrew-stripping script only removed lines starting with `# HE:`, so about 34 trailing Hebrew comments would have reached the submission; (2) the build script renamed a variable and by accident changed the titles of two Q1 D figures to "shown_runs"; (3) the closing Q1 interpretation used a 10 ms threshold although the final decision is 8 ms; (4) internal decision codes, "the student's choice" and "team board" in reader-facing text; (5) a few paragraphs starting in lower case; an empty cell; a variable `raw` overwritten in the Q2 report.
- **Not fixed, left for the owners:** README is still empty; `AI_USAGE.md` is out of date (sections 3, 4, 6, 8; section 9 is the student's); the check text in Q1 C says a broken model gave 21 intervals in the 20-50 ms zone, and the reviewer got 23 with a different random stream; `seaborn` in `requirements.txt` is not used; no install in a brand-new environment was tested.
- **How it was verified:** both stripped drafts ran start to end with no errors (Q1: 13 figures, Q2: 5 figures) and contain no Hebrew characters.

### 2026-11-28, task `t_q1b`: check of the Fano explanation (for section 9)

- **What the AI did:** at the student's request, ran `q1_models.simulate_bursting` for 200 s (seed 123) and computed the Fano factor for several windows, and compared it with a burst train whose bursts start at random times.
- **Result:** Part 1's bursting neuron has Fano 3.37 (50 ms), 3.2 (100 ms), 2.2 (250 ms), 1.38 (500 ms) and 1.10 (1 s). The shortest quiet gap between bursts was 98.5 ms (mean 387.7 ms, CV 0.43). A burst train with random burst starts stays high at every window (3.55, 3.61 and 3.28 at 50 ms, 250 ms and 1 s).
- **What it shows:** the fall of the Fano factor with window size comes from the minimum quiet period (nearly regular burst starts), as the earlier explanation said. The original check (above 2 at every window) fits only random-start bursts.

### 2026-11-28, second neutral review: fixes in the student's own files

- **What the AI did:** reviewed both full drafts again (clean run, numbers re-derived, figures looked at) and, at the student's request, applied every point that belongs to her files: `q2_clean.py` (the second field of `COLUMN_DICTIONARY` now names a section of Q2 B instead of an internal decision code; the `has_SSD` description says Flash Storage is labelled separately), `q1_stats.py` (decision codes removed from docstrings; the unused `rate_over_time` removed together with its import and its test in `Q1_part2_analysis.ipynb`), `Q2_part2_cleaning.ipynb` (the issues register points to sections, two meta rows removed from the opening table, a clearer sentence on Flash Storage and `has_SSD`, reference to "the cleaning notebook" removed, dictionary column renamed "built in"), and `Q1_part2_analysis.ipynb` (the word "random" for the second neuron changed to "irregular"; one rounded number corrected). In the local build script: duplicate imports and a second `RATE` removed, `DURATIONS` of Q1 D renamed, and wording fixes for Part 1's text (an unsourced "100-300 Hz" claim, "CV about 2" to 1.9) and for the Part 3 report (CPU_family and has_SSD limitations).
- **How it was verified:** both rebuilt drafts ran start to end with no errors (Q1: 13 figures, Q2: 5 figures).
- **Not done / to know:** the figure fixes in `Q1_part2_analysis.ipynb` (box plot, rule scatter, Fano band) were made by another process at the same time, not by this step; the AI did not check them against this log. Items for Part 1 and Part 3 were not changed in their files, only in the local build script.

### 2026-11-28, figure review fixes (follow-up to the neutral review)

- **What the AI did:** two independent reviewer agents were started at the student's request: one checked 251 raw rows against the cleaned table by hand and recomputed nine new columns for all 1,275 rows (no errors found; 8 debatable conventions listed), the other reviewed all 18 figures with the `dataviz` skill. The AI then fixed the main findings and the smaller ones: threshold curve marks 8 ms, accuracy shown as error rate with binomial intervals, Fano curve as mean of 30 recordings with a band (the text now says about 1.4 at 1 s and 0.96 to 0.98 for the irregular neuron), one colour meaning per figure, labels and legends moved, README drafted. Fixes to Part 1 and Part 3 figure cells were made only in the local build script, not in their files.
- **How it was verified:** both drafts ran start to end without errors after the changes (Q1 about 35 s, Q2 about 26 s) and the AI looked at every changed figure. The colour-blind safety of the palette was not computed.
- **Not done:** the pooled "24+ GB" bar in the RAM scatter, and a single raster instead of two near-identical ones, were left as they are.

## Appendix C. Log of Part 3 (Ohad)

### 2026-11-25, task `t_q2c`, step C0 (setup and variable check)

- **What the AI did:** read the decision board and Part 2's cleaning code, then wrote the setup cells of `Q2_part3_analysis.ipynb`: loading `load_clean()`, an `assert` check that the columns we rely on exist and have no missing values, the new column `RAM_log2`, and a table of RAM levels with counts. Also created the virtual environment from `requirements.txt`.
- **What the student decided:** the Part 3 decisions on the board (`qs`, `tr`, `ram_rep`, `ram_m`, `viz`, `g_test`, `g_n`, `q_tpl`, `o_def`, `o_other`, `o_treat`), all choosing the board's recommended option. The student asked for a Hebrew explanation of the reason behind each choice. The student also noticed that `g_style` and `g_verify` have Q1-style examples but apply to Q2 too.
- **How it was verified:** the notebook was run from top to bottom in a copy; the checks passed (1275 rows, 32 columns, no missing values, `RAM_log2` equals 1, 3 and 6 for 2, 8 and 64 GB). The RAM level counts match Part 2's audit (2 GB: 16, 24 GB: 3, 32 GB: 17, 64 GB: 1).
- **What went wrong:** nothing yet. Open point: the board says RAM levels with fewer than 20 laptops are "flagged or merged"; the AI did not choose, and only flagged them. The merge decision is left for the box plot step.

### 2026-11-25, task `t_q2c`, step C1 (RAM and price, raw association)

- **What the AI did:** wrote the question 1 headings (why interesting, variables and observations, method) and one code cell computing Pearson on raw values, Pearson on the log-log scale, and Spearman.
- **What the student decided:** the method (`ram_m`: Spearman and Pearson on log-log, then OLS with controls); the student also chose to push directly to `main`, as the team agreed, after asking the AI to check how Tal pushes.
- **How it was verified:** every coefficient is computed in the notebook, not typed by hand. Two checks in the code: Spearman is the same on the raw and on the log scale (the log keeps the order), and Pearson matches an independent `numpy.corrcoef`. The results (raw Pearson 0.740, log-log Pearson 0.771, Spearman 0.764) agree with the unverified numbers in the team notes (about 0.74, 0.77 and 0.76), which are now confirmed in code.
- **What went wrong:** nothing in this step. Side note: the student expected that Tal pushed through branches; the AI checked the git history and found that all her commits are directly on `main`, which is the team rule, so no change in method was needed.

### 2026-11-25, task `t_q2c`, step C2 (RAM and price, regression with controls)

- **What the AI did:** wrote small OLS helper functions with `numpy` (design matrix, least squares fit, bootstrap confidence interval) and six models that add controls one group at a time (CPU tier, laptop type, SSD, resolution, brand). `statsmodels` is not in `requirements.txt`, so no new package was added.
- **What the student decided:** the method (`ram_m`) and the list of controls. The student did not choose the details below; they are AI choices to confirm or change: resolution enters as megapixels in a straight line, the baseline brand is Acer (first alphabetically), the bootstrap uses 1,000 resamples and a fixed seed, and the models are added in the order CPU tier, laptop type, SSD, resolution, brand.
- **How it was verified:** the helpers were tested on data with a known answer (y = 1 + 2x gives coefficients 1 and 2 and R2 of 1) and on the real data (the one-variable slope equals the Pearson correlation times the ratio of standard deviations). Model 0 agrees with that check. All numbers are computed in the notebook.
- **Result (to be interpreted later, not yet in the report):** the RAM coefficient per doubling falls from 0.641 (about +90% in price) with no controls to 0.301 (about +35%, 95% bootstrap interval about 30% to 40%) with all controls.
- **What went wrong:** nothing in this step.

### 2026-11-25, task `t_q2c`, step C3 (RAM and price, scatter figure)

- **What the AI did:** wrote the section "Figure: RAM against price": the merge of RAM levels 24, 32 and 64 GB into a "24+" group, a table of the groups, and the scatter figure (jitter, median line per group, log price axis), saved to `figures/` at 200 dpi, with a caption under it.
- **What the student decided:** the figure rules (`g_style`: axis names with units, same limits when comparing, a caption, a readable font) and how to treat the rare RAM levels. The student first asked which option is statistically better and what each loses; the AI explained that no data is lost either way (the choice is detail against reliability of the summary), recommended the merge, and the student accepted the recommendation.
- **How it was verified:** the notebook checks that no laptop is lost in the grouping (the counts add up to 1,275) and that the "24+" group has exactly 21 laptops. The caption numbers (498, 1,895 and 3,073 euro) come from the group table printed in the notebook.
- **What went wrong:** the first version of the figure had overlapping tick labels (the `n=` counts under the RAM levels), clutter from small tick labels on the log axis (such as 6x10^3), and a text note placed far from the line it described. We looked at the figure, found these and fixed them. A first run also failed on a broken string in a notebook cell (a line break inserted by the AI's own script in an f-string); fixed, and the notebook now runs.

### 2026-11-25, task `t_q2c`, step C3 follow-up (price labels on the figure)

- **What the AI did:** at the student's request, added the price in euro above each median line of the RAM scatter figure (only the specific values, no extra grid lines), and added the group mean to the printed group table for comparison.
- **What the student decided:** to label the lines with their price in euro. The student wrote "average price"; the lines in the figure are medians (decision `viz`), so the AI labelled the median and pointed out that the mean is slightly different (for example 4 GB: median 498, mean 576 euro). Whether to show the mean instead, or both, was left to the student.
- **How it was verified:** the labels come from the same table that draws the lines (printed in the notebook), and the figure was inspected by eye after the change.
- **What went wrong:** nothing.

### 2026-11-25, task `t_q2c`, step C4 (RAM and price, box plot)

- **What the AI did:** wrote the "box plot by RAM level" section: the quartiles table per RAM group, the box plot (same groups, same price range and ticks as the scatter figure, median price written next to each box, the 2 GB group dashed in red), the median ratios for doubling RAM, and a caption. Saved to `figures/q2_ram_vs_price_boxplot.png` at 200 dpi.
- **What the student decided:** to keep the median price written next to the lines (the AI had compared this with putting the values on the price axis and recommended the labels next to the lines); the student also made clear that the intended statistic was the median, not the mean.
- **How it was verified:** the figure was inspected by eye. The caption's numbers (the quartiles of the 4, 6, 8 and 12 GB groups and the ratios 2.2 and 1.7) come from the tables printed in the notebook, not from memory.
- **What went wrong:** nothing in this step. Note for the final merge: the figure code reuses variables from the scatter section (`groups`, `order`, `FIG_DIR`, `PRICE_YLIM`, `NullFormatter`), so the two sections must stay in this order.

### 2026-11-25, task `t_q2c`, step C5 (SSD vs HDD, test and effect size)

- **What the AI did:** wrote the headings of question 2 (why interesting, variables and observations, method) and the code for the comparison of SSD-only and HDD-only laptops: a function for the rank-biserial effect size with three checks, the Mann-Whitney test, bootstrap intervals (2,000 resamples, fixed seed) for the effect size and for the ratio of the median prices, and a descriptive table of every storage type.
- **What the student decided:** the method (`g_test`, `g_n`); and which groups to compare. The board did not say. The student asked for an explanation of the Holm correction and of what is best; the AI explained and recommended SSD-only against HDD-only as the tested comparison, with the mixed `SSD + HDD` and `Flash Storage` groups shown for context but not tested; the student chose that.
- **How it was verified:** the effect size function passes three checks: a toy example with a known answer (8/9), a direct count over all pairs of laptops, and `scipy`'s Mann-Whitney U statistic. Every number is computed in the notebook.
- **Result (to be interpreted later):** SSD-only median 1,197 euro and HDD-only median 598 euro; ratio about 2.0 (interval about 1.87 to 2.18); rank-biserial 0.674 (interval 0.625 to 0.722).
- **What went wrong:** nothing in this step. The Holm correction is not applied here, because there is a single comparison; it will be used in the brand question.

### 2026-11-25, task `t_q2c`, step C6 (SSD vs HDD, figure)

- **What the AI did:** wrote the section "Figure: price by storage type": a box plot of all five storage groups with the same price range and ticks as the RAM figures, the tested groups (SSD-only, HDD-only) in blue, the context groups in grey, the group under 20 laptops dashed and red, the median in euro next to each box, and a caption. Saved to `figures/q2_ssd_vs_hdd_boxplot.png` at 200 dpi. The title quotes the result table computed earlier.
- **What the student decided:** to show the mixed `SSD + HDD` and `Flash Storage` groups for context only, without a test (decided in the previous step); the figure rules from `g_style`.
- **How it was verified:** the figure was inspected by eye. The medians and quartiles in the caption come from the storage table printed in the notebook.
- **What went wrong:** nothing in this step. The caption says that the reason for the low price of Flash Storage laptops was not checked; it is not claimed.

### 2026-11-25, task `t_q2c`, step C6 follow-up (figure split in two panels)

- **What the AI did:** at the student's suggestion, split the SSD vs HDD figure into two panels with a shared price axis: the main finding (SSD-only against HDD-only) on the left, drawn larger and in blue, and the supplementary groups (`SSD + HDD`, `Flash Storage`, `Other storage`) on the right, in grey and not tested. The notebook text and the caption were updated to describe the two panels.
- **What the student decided:** the split and the emphasis; the design idea was the student's.
- **How it was verified:** the figure was inspected by eye after the change; both panels use exactly the same price range because they share the axis (decision `g_style`).
- **What went wrong:** nothing in this step.

### 2026-11-25, task `t_q2c`, step C7 (brand premium, raw comparisons)

- **What the AI did:** wrote the headings of question 3 (why interesting, variables and observations, method), a table of the brands, a Holm correction function, a function that compares two groups (medians, ratio of medians, rank-biserial effect size, bootstrap intervals, Mann-Whitney p-value), and the four comparisons: Apple and MSI, each against Acer and Lenovo.
- **What the student decided:** the method (`g_test`, `g_n`); and which comparisons to make. The board did not say. The AI offered three designs (four pairs, all eight brands against Acer, or two pooled comparisons) and the student chose the four pairs.
- **How it was verified:** the Holm function was checked against a hand calculation (p-values 0.01, 0.04, 0.03 give 0.03, 0.06, 0.06), and the comparison function on two groups with a known answer (effect size 1 and ratio 10). Every number is computed in the notebook.
- **Result (to be interpreted later):** raw median ratios against Acer are 2.34 (Apple) and 2.80 (MSI), and against Lenovo 1.49 (Apple) and 1.78 (MSI); the rank-biserial values are 0.92, 0.48, 0.93 and 0.58. All four Holm-corrected p-values are below 0.001. Apple has only 21 laptops, so its intervals are wide. MSI has the highest median of all brands (1,599 euro), above Apple (1,340 euro).
- **What went wrong:** the first version of the Holm test had a wrong expected value that I (the AI) wrote by hand: for p-values 0.5 and 0.9 I expected 1.0 and 0.9, but Holm never lets the corrected values go down, so the right answer is 1.0 and 1.0. The test failed, I checked the function against the definition, found that the function was right and the test expectation was wrong, and corrected the test.

### 2026-11-25, task `t_q2c`, steps C8 and C9 (brand after controls, figure, sensitivity, interpretations)

- **What the AI did:** wrote the regression of `log_price` with brand as a control and turned the brand coefficients into four adjusted price ratios (Apple and MSI against Acer and Lenovo) with bootstrap intervals; a two-panel figure (raw against adjusted ratios, and the price of the four brands) with a caption; a sensitivity table that recomputes the key numbers of the three questions without the 48 near-duplicate rows; and the interpretation text of the three questions, in three parts: what we observed, what the analysis supports, and what we cannot conclude.
- **What the student decided:** the method of the question (`g_test`, `g_n`) and the four pairs (previous step); the figure layout (main finding emphasised, as in the SSD figure). The student must read the interpretation texts and change anything they do not agree with: they are drafts written by the AI, and the student is responsible for being able to explain them.
- **How it was verified:** the contrasts between brands were checked against a refit that uses Lenovo as the baseline (the coefficients agree to 1e-9). Every number in the interpretation texts was compared by hand with the tables printed in the notebook. The sensitivity table shows that no key number changes materially when the near-duplicate rows are removed (largest change: the RAM effect per doubling, 35.1 percent against 35.8 percent).
- **What went wrong:** the first version of the brand figure drew no intervals for the raw ratios. My code used a wrong column name inside a condition that silently skipped the intervals instead of failing. The figure was inspected by eye, the missing intervals were noticed, and the code now uses the right names. The legend also covered one label, and the axis cut another; both were fixed.

### 2026-11-26, task `t_q2d`, steps D1 and D2 (outliers: Tukey fences and residuals)

- **What the AI did:** wrote the opening of the outlier section (the decisions, the definition of an outlier, conditional against unconditional); the Tukey fences on the log price; and the diagnostics of the specification model: leverage, standardized residuals and Cook's distance, written with `numpy` and tested.
- **What the student decided:** the methods (`o_def`: Tukey on log price and residuals from a specification model); and which variables the specification model uses: the specification only, without the brand (RAM as log2, SSD, resolution, CPU tier, laptop type). The board did not say this, so the AI explained the options in Hebrew and the student chose. The student had first pointed out that the AI had not explained the question and how to approach it.
- **AI choices to confirm or change:** the standardized residual is the internally studentized version (it divides by the leverage too); the threshold for a large Cook's distance is `4 / n`; the resolution enters as megapixels in a straight line.
- **How it was verified:** the Tukey function on a toy example with a known answer, and against `pandas.quantile`; the leverage on a toy regression with known values (0.6, 0.3, 0.2, 0.3, 0.6), the fact that the leverages add up to the number of parameters, and a direct calculation with the pseudo-inverse on the real model. All numbers are computed in the notebook.
- **Result (to be interpreted later):** Tukey on log price flags one laptop (Razer Blade Pro, 6,099 euro). The residual rule flags seven laptops (six more expensive than expected, one cheaper), none of them flagged by Tukey. Six are HP, Dell or Lenovo laptops with names that suggest business or workstation lines; we have not checked this, so it is only a guess. 68 laptops are above the `4 / n` rule of thumb for Cook's distance.
- **What went wrong:** nothing in these steps.

### 2026-11-26, task `t_q2d`, step D3 (outliers that are not about price)

- **What the AI did:** wrote the three checks of decision `o_other`: physical fit (a regression of weight on screen size and laptop type, flagging a standardized residual above 3 in absolute value), rare configurations and their leverage (RAM of 24 GB or more, or a CPU or GPU model that appears in no other laptop), and the price spread within the same configuration (the near-duplicate rows).
- **What the student decided:** to do these three checks (`o_other`), after asking the AI to explain the absolute value and the threshold 3 of the residual rule; the AI explained that the absolute value catches both sides and that 3 is a rule of thumb (about 3.4 laptops in 1,275 by chance if the residuals were normal).
- **AI choices to confirm or change:** the weight model is linear in screen size plus laptop type, and uses the same threshold 3 (the board did not set a rule for weight); what counts as a rare configuration; the leverage threshold `2 * k / n`.
- **How it was verified:** the weight model reuses the diagnostics already tested in the previous step; the near-duplicate groups are checked against Part 2's flag (the same 48 laptops). All numbers are computed in the notebook.
- **Result (to be interpreted later):** 31 laptops are flagged by weight, almost all 17-inch gaming laptops of 4.2 to 4.7 kg, many of them repeated listings of the same model (for example Alienware 17). That is about ten times more than the 3.4 expected by chance, so the residuals are not normal and the weight model is simple; these laptops are heavy for real, not errors. Two Alienware 17 rows have a screen of 15.6 inches or the type Notebook, which does not fit the model name; we have not checked this. Laptops with 24 GB or more RAM have a higher leverage than the others (a third of them above the threshold), but the five highest-leverage laptops are workstations and business laptops that fit the model well. The price spread inside the same configuration is small (median ratio 1.09, the largest 1.72, Yoga Book 319 against 549 euro): the spread of the log price is 0.124 inside a configuration against 0.282 left unexplained by the specification model.
- **What went wrong:** nothing in this step.

### 2026-11-26, task `t_q2d`, step D4 (before and after removing the unusual observations)

- **What the AI did:** answered the student's question about two suspicious Alienware 17 rows (a screen of 15.6 inches and the type Notebook, against 17.3 inches and Gaming in the other rows of the same model): the values are in the raw file unchanged, `clean()` keeps the original columns and removes no rows, and Part 2's audit did not compare the screen size or the type with the model name, so this is a gap in the checks and not a cleaning mistake. Then wrote the before-and-after comparison of decision `o_treat`: for six scenarios, the mean and median price, Pearson (raw and log-log), Spearman and the regression coefficient of RAM.
- **What the student decided:** to keep the unusual observations in the main analysis and compare (`o_treat`). The student asked whether the two rows come from a mistake of Part 2's cleaning; the answer is no.
- **AI choices to confirm or change:** the six scenarios (all laptops; without the Tukey outlier; without the residual outliers; without both; without the 64 GB laptop; without all 24+ GB laptops) and the choice to show Pearson on both the raw and the log-log scale.
- **How it was verified:** the row counts of the scenarios are asserted (1,275, 1,274, 1,268, 1,267, 1,274, 1,254), and the "all laptops" column is asserted to match the Spearman and the RAM effect computed in question 1. All numbers are computed in the notebook.
- **Result (to be interpreted later):** the key numbers hardly change. Removing the Tukey and residual outliers changes the median price by at most 9 euro, Spearman by 0.001 and the RAM effect from 35.1 to 32.6 percent per doubling. The largest change is when the 21 laptops with 24 GB or more are removed: Pearson on raw values drops from 0.740 to 0.711, and the RAM effect to 32.1 percent. The mean price moves more (from 1,135 to 1,121 euro without the outliers) than the median (from 989 to 980).
- **What went wrong:** nothing in this step. We have not verified with an external source that the two Alienware rows are errors; this is a hypothesis.

### 2026-11-26, task `t_q2d`, step D5 (interpretation of the outlier section)

- **What the AI did:** wrote the interpretation of Q2 D in three parts: what we observed, what the analysis supports, and what we cannot conclude.
- **What the student decided:** to keep the unusual observations in the analysis (`o_treat`). The student must read the text, change anything they do not agree with, and be able to explain it: it is a draft written by the AI.
- **How it was verified:** every number in the text was compared by hand with the tables printed in the notebook (the fences, the counts of flagged laptops, the before-and-after table, the leverage shares, the price ratios and the two spreads of the log price).
- **What went wrong:** nothing in this step. The statement about the two Alienware rows is a hypothesis (comparison with other rows of the same model) and is written as one.

### 2026-11-26, task `t_q2d`, follow-up (table in the interpretation)

- **What the AI did:** at the student's request, added the before-and-after table to the "What the analysis supports" part of the Q2 D interpretation, with columns named by what is removed.
- **What the student decided:** to put the table in the interpretation text, and to name the columns by the kind of outlier removed.
- **AI choice to confirm:** the 64 GB laptop and the 24+ GB laptops are named "high leverage" and not "outliers", because neither rule flags them (they are rare configurations, section 4b). The student can change the wording.
- **How it was verified:** a script compared every number of the markdown table with the table printed by the executed cell, and they match.
- **What went wrong:** the first check script failed on a coding error of mine (it treated a list as text); I fixed the script and ran it again.
