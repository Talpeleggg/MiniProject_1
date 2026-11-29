# Mini Project 1: from data generation to scientific analysis

Course: Neuroscience Data Analysis with Python. Two questions, each in its own notebook.

| Question | Notebook | What it does |
|---|---|---|
| Q1 | `Q1_neural_spikes.ipynb` | Simulates three neurons (regular, irregular, bursting) at the same mean rate of 10 Hz, explores and compares their firing patterns, tests that the simulation implements the intended models, and studies new realizations. |
| Q2 | `Q2_laptop_analysis.ipynb` | Exploratory analysis of a laptop price dataset (1,275 laptops): data audit, cleaning and new variables, three analytical questions, unusual observations, and a short report. |

## Team and division of work

| Student | Sections |
|---|---|
| Shahar | Q1 A (models), Q1 C (validation), Q1 interpretation, Q2 E (report) |
| Tal | Q1 B (exploration), Q1 D (new realizations), Q2 A (audit), Q2 B (cleaning), merging the parts into the final notebooks |
| Ohad | Q2 C (analytical questions), Q2 D (unusual observations) |

Each section heading in the notebooks names its author.

## Repository structure

```
README.md             this file
requirements.txt      exact package versions
Q1_neural_spikes.ipynb
Q2_laptop_analysis.ipynb
AI_USAGE.md           how AI tools were used and how their output was checked
data/                 laptop_price_dataset.csv (a copy of the file we received)
figures/              every figure the notebooks save (PNG, 200 dpi)
```

## How to run

Developed and tested with Python 3.14.3.

```
python -m venv .venv
.venv\Scripts\activate          # Windows; on macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
jupyter lab
```

Open each notebook and choose **Kernel > Restart & Run All**. Run them from the repository root, because they read `data/` and write to `figures/`. Everything is self-contained: every function is defined in the notebook, in the section that explains it, and no other project file is imported.

Both notebooks run from start to end without errors. They are deterministic: every random step uses a fixed seed, so a second run gives the same numbers and figures. Measured on a Windows laptop in a new virtual environment installed only from `requirements.txt`: each notebook takes about one to one and a half minutes.

The raw data file is never modified. The assignment names it `laptop-price-dataset.csv`; the file we received is called `laptop_price_dataset .csv` (with a space), and we use a copy without the space in `data/`.

## What is in each notebook

**Q1**
- **A. Models.** Intervals between spikes are drawn from a Gamma distribution plus a 2 ms refractory period. The Gamma shape sets the regularity (k = 400 regular, k = 1 Poisson-like). The bursting neuron has a random number of spikes per burst (2 + Poisson(2)), about 5 ms between spikes inside a burst, and a quiet gap of at least 50 ms between bursts. Every neuron starts 2 s before the recording, and the spike times are checked to be inside the recording, in increasing order and at least 2 ms apart. The parameters are our modelling choices, not fitted to recorded data. A raster shows the three neurons side by side, with a zoom on one burst.
- **B. Exploration.** Interval distributions on a log axis, return map, threshold and Fano-factor curves, a statistics table (rate, CV, LV, Fano factor, share of short intervals, serial correlation) and a diagram of how each neuron is built.
- **C. Validation.** Checks of order and positivity, regularity of the regular neuron, burst structure and the burst parameters themselves (burst size, intervals, quiet period, rate), reproducibility with the same seed, the CV against its theoretical value for several Gamma shapes (on short and on long recordings), the shape of the irregular distribution (KS test), and the effect of recording length from 10 ms to 500 s. Three checks were confirmed to be able to fail (on a non-regular neuron, a broken burst model, and a wrong Gamma shape).
- **D. New realizations.** Five realizations shown, 1,000 for the statistics, and a simple two-threshold rule that tells the three patterns apart on new simulations, with its accuracy for recordings of 1 to 30 s, and a test of where the rule breaks (neurons between the categories).

**Q2**
- **A. Audit.** What a row is, variable types, missing values, near-duplicates, ranges and units, consistency between columns, and a register of the problems with the decision to fix or only document each.
- **B. Cleaning.** One name for each operating system, `Storage_type` and total storage extracted from `Memory`, screen pixels, touchscreen, processor tier and family, log price, and helper columns for rare categories. Every transformation is validated with a cross-tabulation, an independent second computation, and a spot check of 15 random rows. The cleaned table has 1,275 rows and 33 columns, and no row is removed.
- **C. Analytical questions.** (1) RAM and price, with correlation and a regression with controls; (2) SSD-only against HDD-only laptops; (3) brand premium, raw and after controlling for the specification. Each has the same five parts (why, variables, method, figure, interpretation), and a check that the results hold without the near-duplicate rows.
- **D. Unusual observations.** Tukey fences on the log price, residuals from a specification model, and non-price checks. Nothing is removed automatically; results are compared before and after.
- **E. Report.** A short report that separates what was observed, what the analysis supports, and what cannot be concluded, with figures, numbers and limitations.

## Main findings

- **Q1.** All three neurons fire at about 10 Hz, so the mean rate alone cannot tell them apart. The variability of the intervals does: CV is about 0.05 (regular), 1 (irregular) and 1.9 (bursting), and the share of intervals shorter than 8 ms is 0, about 0.06 and about 0.75. A threshold rule on these two measures classified all 3,000 new 5 s recordings correctly. This is easy because the three models are very different by design, and it does not show the same accuracy on real neurons.
- **Q2.** More RAM, an SSD and a premium brand all go with higher prices, but much of each raw gap is shared with the rest of the specification. A doubling of RAM goes with a price about 90 % higher in the raw data and about 30 to 35 % higher after controls (35 % in the main model, 29 % with the processor family instead of the processor tier). SSD-only laptops have a median price about twice that of HDD-only laptops. Apple keeps a premium of about 24 to 33 % over Acer after controls (Toshiba and HP have similar premiums over Acer), while MSI against Lenovo shows no clear premium. These are associations in this dataset, not causes.

## Limitations

- Q1: the models and their parameters are our choice, and a 5 s recording is short (about 50 spikes), so single-recording numbers are noisy.
- Q2: the dataset has no documentation (collection date, sampling), 48 rows are near-duplicates that we kept, `Dedicated_GPU` is decided by company only, the processor tier `Other` mixes several processor families, and 1 TB is counted as 1000 GB.

## Use of AI

AI tools were used for parts of the work. `AI_USAGE.md` lists the tools, the tasks given to them, examples of their output, how it was checked, and the cases where each of us challenged or changed a suggestion.
