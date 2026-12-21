# The cost of a missed tip

**Which mistakes disappear at full scale?** On 20,000 late-January rides the full model removes 28 misses and 33 false alarms versus 100k rows. Yet if a miss costs only a tenth of a false alarm, the cheapest model is 25k LightGBM.

**[▶ Watch and try the interactive replay](https://himanshu748.github.io/tabpfn-workshop/missed/)** · [Download MP4](https://raw.githubusercontent.com/himanshu748/tabpfn-workshop/main/missed/walkthrough.mp4) · [Actual terminal output](transcript.txt) · [Code](run.py)

## [When should you skip the model?](study.md)

When a miss costs five false alarms, always predicting a positive tip beats every measured fixed threshold in both windows.

[Reproduce the comparison](https://github.com/himanshu748/tabpfn-workshop/blob/main/STUDIES.md)

![Results](https://raw.githubusercontent.com/himanshu748/tabpfn-workshop/main/missed/result.png)

## How it works

Reconstruct integer confusion counts from accuracy, balanced accuracy and the majority baseline. Vary --miss relative to a unit false alarm and optionally set --rate for a label-shift scenario. Class-conditional error rates are held fixed. This is an error audit, not a recommendation to treat riders differently.

## Run locally

From this directory with Python 3.12, run the following commands.


```bash
python run.py
python run.py --miss 0.1
```

## Evidence and reproduction

This project uses **existing model runs** from [tabpfn4-scale-atlas](https://github.com/himanshu748/tabpfn4-scale-atlas). The new contribution is the analysis or decision logic above. No fresh inference is implied. The linked repository contains the model pipeline and data preparation steps. Fresh hosted runs consume allowance. The default demo uses only the Python standard library.

The target is a tip of at least 20% on card-paid NYC Yellow Taxi rides. First week uses January 1–6, 2024 to predict January 7. Month uses January 1–24 to predict January 25–31. Each test sample has 20,000 rides. The cohorts overlap and cannot be pooled as independent tests. Runtime includes fitting and prediction. Hardware describes the client runner, not the remote model server.

| Window | Model | Rows | Accuracy | Seconds | CPUs / GB |
|---|---|---:|---:|---:|---:|
| week | lightgbm | 25,000 | 0.71285 | 0.59 | 8 / 33.6 |
| week | tabpfn4 | 25,000 | 0.74600 | 6.61 | 8 / 33.6 |
| week | lightgbm | 100,000 | 0.73705 | 0.96 | 8 / 33.6 |
| week | tabpfn4 | 100,000 | 0.75000 | 12.96 | 8 / 33.6 |
| week | lightgbm | 399,656 | 0.74490 | 2.65 | 8 / 33.6 |
| week | tabpfn4 | 399,656 | 0.75130 | 49.31 | 8 / 33.6 |
| month | lightgbm | 25,000 | 0.72600 | 0.74 | 4 / 16.8 |
| month | tabpfn4 | 25,000 | 0.75370 | 3.89 | 4 / 16.8 |
| month | lightgbm | 100,000 | 0.74690 | 1.56 | 4 / 16.8 |
| month | tabpfn4 | 100,000 | 0.75650 | 5.98 | 4 / 16.8 |
| month | lightgbm | 500,000 | 0.75540 | 5.35 | 4 / 16.8 |
| month | tabpfn4 | 500,000 | 0.75795 | 27.03 | 4 / 16.8 |
| month | lightgbm | 1,736,579 | 0.75545 | 18.52 | 4 / 16.8 |
| month | tabpfn4 | 1,736,579 | 0.75955 | 100.79 | 4 / 16.8 |

[Week records](https://github.com/himanshu748/tabpfn4-scale-atlas/blob/main/results/scale_week.jsonl) · [Month records](https://github.com/himanshu748/tabpfn4-scale-atlas/blob/main/results/scale_month.jsonl). Follow the linked Reproduce section to rerun the benchmarks. trials.json retains the fields needed for the offline calculation.

[Apache 2.0](LICENSE) covers the project code. Upstream data and models keep their own terms.

## Verify against the source experiment

From this project directory, check out the exact upstream revision and use its outputs directly. For new model calls, follow the [upstream instructions](https://github.com/himanshu748/tabpfn4-scale-atlas/tree/e8ddcca23007e7bc243a5bdce092a863c4726c31).

```bash
SRC=$(mktemp -d)
git clone https://github.com/himanshu748/tabpfn4-scale-atlas.git "$SRC"
git -C "$SRC" checkout --detach e8ddcca23007e7bc243a5bdce092a863c4726c31
python run.py --week "$SRC/results/scale_week.jsonl" --month "$SRC/results/scale_month.jsonl"
```

## Offline check

Run `python check.py` from the repository root with Python 3.12. This checks the decision logic with bundled inputs without making model calls.

The [interactive demo](https://himanshu748.github.io/tabpfn-workshop/missed/) is hosted in the shared gallery. This repository contains the standalone project extracted from [the original folder](https://github.com/himanshu748/tabpfn-workshop/tree/main/missed).

## Run the scale sweep here

`python experiment.py` checks the two archived sweeps and produces [this output](experiment.txt). The raw logs include client hardware, accuracy, elapsed time and usage for every scale. They come from the linked Scale Atlas experiment.

For a new sweep, install `pandas pyarrow numpy scikit-learn psutil lightgbm tabpfn-client==0.11.6` in an isolated environment. Set TABPFN_TOKEN privately. Run `python experiment.py --quote` to download and prepare the public TLC data and estimate usage. Only if you intend to upload the features and spend credits, use `python experiment.py --live-cap N`. Replace N with a positive per-call estimate ceiling. Seven calls can be made. This ceiling is neither a total budget nor a billing guarantee. Fresh logs go in a separate taxi directory. Missing scale points block the decision.
