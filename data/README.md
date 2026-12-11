# Data

Both datasets are public Kaggle datasets. The files the project uses are included in `raw/`,
exactly as downloaded, so no Kaggle account is needed. The Kaggle downloads also contain files the
project does not use (`RedditNews.csv` and the PhraseBank files with lower annotator agreement);
they are left out to keep the submission small. To download both datasets again, use the
commented-out Kaggle commands (`# !pip install kaggle`, `# !kaggle datasets download ...`) near the
top of `notebooks/01_data_cleaning_and_eda.ipynb`: remove the `# ` and run that cell (it needs a
Kaggle API token in `~/.kaggle/kaggle.json`). The notebooks build `processed/` from `raw/`.

## Sources and licenses

| Folder | Dataset | Source | License |
|---|---|---|---|
| `raw/phrasebank/` | Financial PhraseBank v1.0 (Malo et al., 2014): 4,846 English sentences from financial news, labeled positive, neutral or negative by finance experts | Kaggle [ankurzing/sentiment-analysis-for-financial-news](https://www.kaggle.com/datasets/ankurzing/sentiment-analysis-for-financial-news) | CC BY-NC-SA 3.0 (see `raw/phrasebank/FinancialPhraseBank/License.txt`); listed on Kaggle as CC BY-NC-SA 4.0. Non-commercial use only. |
| `raw/stocknews/` | Daily News for Stock Market Prediction (Sun, 2016): top 25 Reddit r/worldnews headlines per trading day and daily DJIA prices from Yahoo Finance, 2008-08-08 to 2016-07-01 | Kaggle [aaron7sun/stocknews](https://www.kaggle.com/datasets/aaron7sun/stocknews) | CC BY-NC-SA 4.0 (Kaggle listing). Non-commercial use only. |

References:
- Malo, P., Sinha, A., Korhonen, P., Wallenius, J., & Takala, P. (2014). Good debt or bad debt: Detecting semantic orientations in economic texts. *Journal of the Association for Information Science and Technology*, 65(4), 782-796.
- Sun, J. (2016). Daily News for Stock Market Prediction. Kaggle dataset, https://www.kaggle.com/datasets/aaron7sun/stocknews

## Raw files

| File | Rows | Columns | Used for |
|---|---|---|---|
| `raw/phrasebank/all-data.csv` | 4,846 | no header: `label` (positive/neutral/negative), `sentence`. Encoding latin-1. | Training and testing the sentiment models |
| `raw/phrasebank/FinancialPhraseBank/Sentences_AllAgree.txt` | 2,264 | `sentence@label`, sentences where all annotators agreed | The "all-agree" test subset |
| `raw/stocknews/Combined_News_DJIA.csv` | 1,989 | `Date`, `Label` (Kaggle's label: 1 if the DJIA closed higher, 0 otherwise), `Top1`...`Top25` (headlines) | The headlines (Kaggle's `Label` is only compared with our own labels) |
| `raw/stocknews/upload_DJIA_table.csv` | 1,989 | `Date`, `Open`, `High`, `Low`, `Close`, `Volume`, `Adj Close` | The DJIA prices |

## Processed files (made by the notebooks)

These are not included in the submission. Running the notebooks makes them again. If a notebook
needs one that is missing, it runs the notebook that makes it first.

| File | Made by | One row per | Columns |
|---|---|---|---|
| `processed/headlines_long.csv` | notebook 01 | headline (49,700) | `date`, `rank` (1-25), `headline` (artifacts removed), `headline_clean` (lowercase tokens, stopwords removed, negation/direction words kept) |
| `processed/djia_daily.csv` | notebook 01 | trading day (1,989) | `date`, prices, `ret` (daily return of the adjusted close), `up_same` (1 if today closed higher), `up_next` (1 if the next trading day closes higher: **our target**), `kaggle_label` |
| `processed/daily_vader.csv` | notebook 01 | trading day | `vader_mean` (mean VADER compound score of the day's headlines), `vader_neg_share`, `vader_pos_share`, `n_headlines` |
| `processed/headline_scores.csv` | notebook 02 | headline (49,700) | the `headlines_long.csv` columns plus the best finance model's `p_negative`, `p_neutral`, `p_positive`, `fin_label` and `fin_score` (P(pos) - P(neg)) |
| `processed/daily_features.csv` | notebook 04 | trading day | `date`, `adj_close`, `ret`, `up_same`, `up_next`, `fin_mean` (mean finance score of the day's headlines), `fin_neg_share`, `fin_pos_share`, `n_headlines`, `vader_mean`, `vader_neg_share`, `ret_t` (today's return), `ret_tm1` (yesterday's return) |

Notebook 04 also writes the market model results to `results/market_results.csv`, and notebook 05
reads them back.
