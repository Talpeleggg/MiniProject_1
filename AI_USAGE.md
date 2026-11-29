# AI_USAGE.md

## Division of work

| Student | Sections | Where in the final notebooks |
|---|---|---|
| Shahar | Q1 A (models), Q1 C (validation), Q1 interpretation, Q2 E (report) | `Q1_neural_spikes.ipynb` sections A, C and the closing interpretation; `Q2_laptop_analysis.ipynb` section E |
| Tal | Q1 B (exploration), Q1 D (new realizations), Q2 A (audit), Q2 B (cleaning); merging the parts into the two final notebooks | `Q1_neural_spikes.ipynb` sections B and D; `Q2_laptop_analysis.ipynb` sections A and B |
| Ohad | Q2 C (analytical questions), Q2 D (unusual observations) | `Q2_laptop_analysis.ipynb` sections C and D |

Each section heading in the notebooks names its author.

## 1. AI tools used

All three of us worked with Claude Code (Anthropic, desktop app); Shahar used the Claude Opus 5.5 model and Tal used Claude Sonnet 5.5. No other AI tool was used.

## 2. How we worked with the AI

The AI proposed and we decided, before every analytical step. For this the AI built a decision board: each decision with its options, a short scientific or statistical background, and one recommended option. Nothing was chosen in advance; a decision existed only after one of us chose it. The reasons for the decisions are written in the notebooks.

## 3. Tasks we gave to the AI

- Reading the assignment PDF and translating it into Hebrew; a first look at the dataset.
- Writing the code of each section from our decisions: the neuron models, the statistics functions, the validation checks, the cleaning functions, the statistical helpers (regression, bootstrap, Holm correction, effect size, leverage), and the figures.
- First drafts of the interpretation texts, written from the printed results. Each of us is responsible for the text of their own sections.
- Merging the three parts into the two final notebooks, and two independent reviews at the end: a row-by-row check of the cleaned table, and a critical review of all figures.

## 4. Important code and suggestions from the AI

- The neuron models: intervals drawn from a Gamma distribution (one parameter, the shape k, sets how regular a neuron is), and a burst model with short intervals inside bursts and a minimum quiet period between them.
- The parser of the `Memory` column that builds `Storage_type` and the total storage.
- The regression with controls (RAM, processor, laptop type, SSD, screen, brand), written with `numpy`, with bootstrap intervals.
- A report (Q2 E) whose sentences are built by code from the results, so the text changes when the numbers change.

## 5. How we verified the AI's output

- Every number in the text comes from code in the notebook.
- Every function was tested on inputs whose answer is known before it was used on the data.
- Q1: checks that the simulation implements the intended model, including checks that were shown to be able to fail.
- Q2: every transformation is compared with the raw data (cross-tables, a second independent computation, 15 random rows checked by eye). An independent check of 251 rows found no errors.
- Both notebooks run from start to end in a new environment installed only from `requirements.txt`.

## 6. Mistakes of the AI that we caught

- The first Q1 model started each neuron at a random time in its first interval. A check showed that the irregular neuron fired too much in short recordings (10.1 Hz at 5 s, 11 Hz at 0.5 s). We fixed the model (a 2 s warm-up) instead of only documenting it.
- Before any code, the AI estimated the CV of the bursting neuron at about 1.6. The simulation gave about 1.9.
- Some tests written by the AI had wrong expected values (the order of the storage label, the Holm correction). In both cases the function was right and the test was corrected.
- Some figures had problems the AI did not notice at first (missing intervals, overlapping labels, a cut axis that exaggerated a small difference). We found them by looking at the figures and fixed them.

## 7. An assumption, mistake or suggestion that we challenged, changed or verified independently

Written by the students in Hebrew. Translated into English with AI help.

### 7.1 Tal (Part 2): the Fano-factor check

At first the AI wrote the checks of the Fano-factor curve on a basic (stand-in) neuron model, before Shahar sent her model. It could not predict what her model would look like. It set in the check that the Fano factor of the bursting neuron must be above 2 for all window sizes, and this number was calibrated on the stand-in model and not on the real one.

When we ran the code on Shahar's model, the check failed. The Fano factor of the bursting neuron fell from 3.4 in a window of 50 milliseconds to 1.1 in a window of one second.

The easy solution was to lower the number 2 so that the check would pass, or to change the model so that it fits the check. I decided not to do that, and not to change things by hand to get nice results. First I wanted to understand why it happens.

It turned out that in Shahar's model there is a minimal quiet period between bursts, so the bursts arrive at an almost constant pace. In a short window one can catch a burst or miss it, so the Fano factor is high. In a long window about the same number of bursts enters each time, so the Fano factor is low. We checked this in a simulation of 200 seconds: the Fano factor was 3.4 in a window of 50 milliseconds, 2.2 in a window of 250 milliseconds and 1.1 in a window of one second. When the bursts started at completely random times, the Fano factor stayed high in all windows (between 3.3 and 3.6). That is, the model is right and the check was wrong. We fixed the check: above 2 up to a window of 250 milliseconds, and above 1 in all windows.

I learned from this not to treat the suggestions of the AI as obvious. Like me, who investigates and sometimes errs, it too can make inaccurate assumptions. It is like another person, and one should be critical of it too.

*Note: the numbers above come from one simulation. In the final notebook the Fano curve is the average of 30 simulations, so at a window of one second it is about 1.4.*

### 7.2 Shahar (Part 1)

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

### 7.3 Ohad (Part 3): two Alienware 17 rows

In section D we checked physical fit (weight against screen size and type), and 31 laptops were flagged. Two of them (both of the Alienware 17 model) did not match the other rows of the same model:

1. A 15.6 inch screen (in the 13 other rows of Alienware 17 the screen is 17.3 inches).
2. Type Notebook, while all the other rows of the model are Gaming.

Claude marked the two rows as strange and remarked that we had not checked where they came from. Following this I suspected that the anomalies are the result of wrong filtering in the cleaning that Tal did at the early stage, or that it is simply an error in the original data. I also asked whether the anomalies matter for the final result.

What I actually found:

1. Tal checked five physical plausibility rules (which flagged only one laptop) and also the agreement between the specification written in the model name and the columns: the RAM matched in 151 of 151 rows, and the storage in 148 of 151 (the three exceptions are the difference between 1,008 GB and 1 TB). But she did not check the screen size or the type against the model name. The rule "small screen and heavy" is limited to 13.3 inches and below, so 15.6 did not trigger it. This explains why it was not caught, but not where the error came from.

To verify that the source of the error is not Tal, I asked Claude to compare the two rows in the raw file with the clean table, and I checked myself in the tables (rows 458 and 760 in the CSV) and the values came out identical. The cleaning keeps the 15 original columns as they are and does not delete rows, so this is not a result of the cleaning.

Finally, my hypothesis is that the error is in the original data (in the screen size or in the type label), but I did not verify it against an external source.
