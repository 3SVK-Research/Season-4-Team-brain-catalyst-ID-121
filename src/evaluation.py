"""Reproducible classification evaluation."""
import numpy as np
from sklearn.metrics import (
    accuracy_score, balanced_accuracy_score, precision_recall_fscore_support,
    confusion_matrix,
)


def evaluate(y_true, y_pred) -> dict:
    labels = sorted(set(y_true) | set(y_pred))
    _, _, _, per_label_support = precision_recall_fscore_support(
        y_true, y_pred, labels=labels, average=None, zero_division=0,
    )
    precision, recall, f1, _ = precision_recall_fscore_support(
        y_true, y_pred, average="weighted", zero_division=0,
    )
    macro = precision_recall_fscore_support(
        y_true, y_pred, average="macro", zero_division=0,
    )
    cm = confusion_matrix(y_true, y_pred, labels=labels)
    binary_rates = {}
    if len(labels) == 2:
        positive = "scam" if "scam" in labels else labels[1]
        pos_index = labels.index(positive)
        neg_index = 1 - pos_index
        tp = cm[pos_index, pos_index]
        fn = cm[pos_index, neg_index]
        fp = cm[neg_index, pos_index]
        tn = cm[neg_index, neg_index]
        binary_rates = {
            "positive_label": positive,
            "false_positive_rate": float(fp / (fp + tn)) if (fp + tn) else 0.0,
            "false_negative_rate": float(fn / (fn + tp)) if (fn + tp) else 0.0,
        }
    return {
        "accuracy": float(accuracy_score(y_true, y_pred)),
        "balanced_accuracy": float(balanced_accuracy_score(y_true, y_pred)),
        "weighted_precision": float(precision),
        "weighted_recall": float(recall),
        "weighted_f1": float(f1),
        "macro_precision": float(macro[0]),
        "macro_recall": float(macro[1]),
        "macro_f1": float(macro[2]),
        "labels": labels,
        "confusion_matrix": cm.tolist(),
        "support": per_label_support.tolist(),
        **binary_rates,
    }
