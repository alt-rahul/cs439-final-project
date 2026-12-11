# Functions used by more than one notebook in this project.

import html
import os
import re

import nltk
import numpy as np
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize

# Settings shared by all notebooks
SEED = 67                  # random seed, so every run gives the same results
SPLIT_DATE = '2015-01-01'  # time split: train on 2008-2014, test on 2015-2016

# use the NLTK files in the project's nltk_data folder
nltk.data.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'nltk_data'))


# Text cleaning

# words that change the meaning of a financial sentence, so we keep them
KEEP_WORDS = ['not', 'no', 'nor', 'against', 'up', 'down', 'over', 'under', 'above',
              'below', 'off', 'out', 'more', 'most', 'few', 'very', 'too']
# NLTK's English stopword list, saved as english.txt so every file has an extension
stop_words = set(stopwords.words('english.txt')) - set(KEEP_WORDS)


def remove_artifacts(text):
    if not isinstance(text, str):   # empty cells are read as NaN
        return ''
    text = text.strip()
    match = re.fullmatch(r"""b(['"])(.*)\1""", text, flags=re.S)
    if match:
        text = match.group(2)
    text = text.replace("\\'", "'").replace('\\"', '"').replace('\\n', ' ').replace('\\t', ' ')
    text = html.unescape(text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text


def clean_text(text):
    text = remove_artifacts(text).lower()
    words = word_tokenize(text)
    # the tokenizer splits words like didn't into did and n't
    fixes = {"n't": 'not', 'u.s.': 'us', 'wo': 'will', 'ca': 'can'}
    clean_words = []
    for word in words:
        word = fixes.get(word, word)
        if word.startswith("'"):                 # endings like 's and 're
            continue
        if not re.search('[a-z0-9]', word):      # punctuation
            continue
        if word in stop_words:
            continue
        clean_words.append(word)
    return ' '.join(clean_words)


# Logistic regression with gradient descent

def sigmoid(z):
    return 1 / (1 + np.exp(-z))


class LogisticRegressionGD:

    def __init__(self, alpha=0.1, iterations=2000, lam=0.0, threshold=None):
        self.alpha = alpha            # learning rate
        self.iterations = iterations  # maximum number of steps
        self.lam = lam                # L2 penalty strength (0 = no penalty)
        self.threshold = threshold    # stop early when the loss changes by less than this

    def loss(self, X, y, theta):
        h = np.clip(sigmoid(X @ theta), 1e-15, 1 - 1e-15)   # so the log never gets 0
        log_loss = -np.mean(y * np.log(h) + (1 - y) * np.log(1 - h))
        return log_loss + self.lam / 2 * np.sum(theta[1:] ** 2)

    def fit(self, X, y):
        X = np.column_stack([np.ones(len(X)), X])   # add a column of ones for the intercept
        y = np.array(y, dtype=float)
        m, n = X.shape
        theta = np.zeros(n)
        no_penalty_on_intercept = np.ones(n)
        no_penalty_on_intercept[0] = 0

        self.losses = [self.loss(X, y, theta)]
        for i in range(self.iterations):
            h = sigmoid(X @ theta)
            gradient = X.T @ (h - y) / m + self.lam * no_penalty_on_intercept * theta
            theta = theta - self.alpha * gradient
            self.losses.append(self.loss(X, y, theta))
            if not np.isfinite(self.losses[-1]):       # the learning rate is too large
                break
            if self.threshold is not None and abs(self.losses[-2] - self.losses[-1]) < self.threshold:
                break

        self.theta = theta
        self.intercept = theta[0]
        self.coef = theta[1:]
        return self

    def predict_proba(self, X):
        return sigmoid(X @ self.coef + self.intercept)

    def predict(self, X):
        return (self.predict_proba(X) >= 0.5).astype(int)


# Time-ordered split

def train_days(dates, cutoff, label='up_next'):
    is_train = np.array(dates < cutoff)
    if label == 'up_next':
        last_train_day = np.where(is_train)[0][-1]
        is_train[last_train_day] = False
    return is_train
