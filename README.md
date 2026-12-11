# Can the News Predict the Market? - How to Run

You need Python 3.11 or newer. No API keys are needed, because the data is already in `data/raw/`. Internet is only needed to install missing packages.
THE DATA IS TOO BIG TO RUN IN CODENBECH AND SUBMIT. PLEASE GO TO: https://github.com/alt-rahul/cs439-final-project - TO ACCESS ALL DATA AND RUN THE NOTEBOOKS.

## 1. Install

Open a terminal in this folder, then run:

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Windows (PowerShell):
```
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
If PowerShell blocks the second line, run `Set-ExecutionPolicy -Scope Process Bypass` first.

On CodeBench or another JupyterHub, skip this step. The first cell of each notebook installs what it needs.

## 2. Run the notebooks

```bash
jupyter notebook notebooks
```

Run the notebooks in order (01 to 05). In each one, choose Kernel > Restart Kernel and Run All Cells. A notebook can also run on its own: if a file from an earlier notebook is missing, it runs that notebook first.

1. `01_data_cleaning_and_eda.ipynb` - cleaning and exploratory analysis
2. `02_sentiment_models.ipynb` - Question 1: VADER vs finance-trained models
3. `03_gradient_descent.ipynb` - our gradient-descent logistic regression, checked against scikit-learn
4. `04_market_prediction.ipynb` - Question 2: predicting the DJIA
5. `05_final_experiments.ipynb` - tuning, walk-forward test and significance

`notebooks/project_functions.py` holds the few pieces that several notebooks share: the text cleaning, our gradient-descent model and the time-ordered split.

They already contain their outputs, so you can also just read them. Figures are saved to `results/figures/`, the market results table to `results/market_results.csv`, and data files to `data/processed/` (see `data/README.md`).
