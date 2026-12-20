"""Training utilities for lightweight baselines."""
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer


def logistic_pipeline(seed: int = 42) -> Pipeline:
    return Pipeline([
        ("tfidf", TfidfVectorizer(
            lowercase=True, strip_accents="unicode", ngram_range=(1, 2),
            sublinear_tf=True, max_features=12000,
        )),
        ("classifier", LogisticRegression(
            max_iter=1000, random_state=seed, class_weight="balanced",
        )),
    ])
