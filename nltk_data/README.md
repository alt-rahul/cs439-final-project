# Bundled NLTK data

The code needs three small NLTK resources. They are included here (English only) so the
project runs without internet access. `notebooks/project_functions.py` adds this folder to
NLTK's search path.

| Resource | Path | Used for | Source / license |
|---|---|---|---|
| VADER lexicon | `sentiment/vader_lexicon.zip` | VADER sentiment scores | Hutto & Gilbert (2014), MIT license |
| English stopwords | `corpora/stopwords/english.txt` | stopword removal | NLTK stopwords corpus |
| Punkt tokenizer (English) | `tokenizers/punkt_tab/english/` | `nltk.word_tokenize` | NLTK punkt_tab models |

To fetch them yourself instead: `python -m nltk.downloader vader_lexicon stopwords punkt_tab`
