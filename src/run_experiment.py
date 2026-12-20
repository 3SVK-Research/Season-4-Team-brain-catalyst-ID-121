"""Run and compare reproducible lightweight candidates."""
import json
import random
import re
import joblib
import pandas as pd
from sklearn.calibration import CalibratedClassifierCV
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC
from sklearn.model_selection import train_test_split

from .config import DATA_PATH, MODEL_PATH, RANDOM_SEED
from .dataset_pipeline import validate_dataset, dataset_quality_report
from .evaluation import evaluate
from .preprocessing import normalize_text
from .language_detection import detect_language


def candidates(seed: int) -> dict[str, Pipeline]:
    word = dict(lowercase=True, strip_accents="unicode", ngram_range=(1, 2),
                sublinear_tf=True, max_features=12000)
    return {
        "tfidf_logistic_regression": Pipeline([
            ("tfidf", TfidfVectorizer(**word)),
            ("classifier", LogisticRegression(max_iter=1000, random_state=seed,
                                              class_weight="balanced")),
        ]),
        "tfidf_linear_svm": Pipeline([
            ("tfidf", TfidfVectorizer(**word)),
            ("classifier", CalibratedClassifierCV(
                estimator=LinearSVC(random_state=seed, class_weight="balanced"), cv=2)),
        ]),
        "char_logistic_regression": Pipeline([
            ("tfidf", TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5),
                                      min_df=1, sublinear_tf=True, max_features=12000)),
            ("classifier", LogisticRegression(max_iter=1000, random_state=seed,
                                              class_weight="balanced")),
        ]),
        "tfidf_multinomial_nb": Pipeline([
            ("tfidf", TfidfVectorizer(**word)),
            ("classifier", MultinomialNB()),
        ]),
    }


def spelling_variant(text: str, seed: int) -> str:
    rng = random.Random(seed)
    words = re.findall(r"\w+", str(text), flags=re.UNICODE)
    if not words:
        return str(text)
    for word in words:
        if len(word) >= 5 and rng.random() < 0.35:
            i = rng.randrange(1, len(word) - 1)
            swapped = word[:i] + word[i + 1] + word[i] + word[i + 2:]
            text = re.sub(rf"\b{re.escape(word)}\b", swapped, text, count=1)
    return text


def main() -> None:
    frame = pd.read_csv(DATA_PATH)
    errors = validate_dataset(frame)
    if errors:
        raise ValueError("; ".join(errors))
    frame["normalized_message"] = frame["message"].map(normalize_text)
    train, test = train_test_split(frame, test_size=0.25, random_state=RANDOM_SEED,
                                    stratify=frame["label"])
    normalized_train = set(train["normalized_message"])
    overlap = sorted(normalized_train & set(test["normalized_message"]))
    if overlap:
        raise ValueError(f"normalized duplicate leakage detected: {len(overlap)} rows")

    model_results = {}
    fitted = {}
    for name, model in candidates(RANDOM_SEED).items():
        model.fit(train["normalized_message"], train["label"])
        pred = model.predict(test["normalized_message"])
        metrics = evaluate(test["label"].tolist(), pred.tolist())
        metrics["language_wise"] = {}
        for language in sorted(test["language"].unique()):
            subset = test[test["language"] == language]
            subset_pred = model.predict(subset["normalized_message"])
            metrics["language_wise"][language] = evaluate(
                subset["label"].tolist(), subset_pred.tolist())
        model_results[name] = metrics
        fitted[name] = model

    best_name = max(model_results, key=lambda n:
                    (model_results[n]["macro_f1"], model_results[n]["accuracy"]))
    best = fitted[best_name]
    selected = model_results[best_name]
    robust_pred = best.predict(test["normalized_message"].map(
        lambda text: spelling_variant(text, RANDOM_SEED)).tolist())
    selected["robustness"] = evaluate(test["label"].tolist(), robust_pred.tolist())

    results = {
        "status": "executed",
        "seed": RANDOM_SEED,
        "train_rows": len(train),
        "test_rows": len(test),
        "dataset": dataset_quality_report(frame),
        "candidate_models": model_results,
        "selected_model": best_name,
        "selected_metrics": selected,
        "duplicate_leakage": {"normalized_overlap_rows": len(overlap)},
    }
    output = DATA_PATH.parents[1] / "experiments" / "baseline_results.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(results, indent=2, ensure_ascii=False), encoding="utf-8")
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(best, MODEL_PATH)
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
