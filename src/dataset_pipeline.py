"""Dataset validation and duplicate/provenance checks."""
import pandas as pd

REQUIRED_COLUMNS = {"message", "label", "language", "source", "synthetic"}


def validate_dataset(frame: pd.DataFrame) -> list[str]:
    errors = []
    missing = REQUIRED_COLUMNS - set(frame.columns)
    if missing:
        errors.append(f"missing columns: {sorted(missing)}")
        return errors
    if frame[list(REQUIRED_COLUMNS)].isna().any().any():
        errors.append("required fields contain missing values")
    if frame["message"].duplicated().any():
        errors.append("exact duplicate messages found")
    if frame["label"].nunique() < 2:
        errors.append("at least two labels are required")
    return errors


def dataset_quality_report(frame: pd.DataFrame) -> dict:
    return {
        "rows": int(len(frame)),
        "exact_duplicate_messages": int(frame["message"].duplicated().sum()),
        "missing_required_values": int(frame[list(REQUIRED_COLUMNS)].isna().sum().sum()),
        "language_distribution": frame["language"].value_counts().to_dict(),
        "label_distribution": frame["label"].value_counts().to_dict(),
    }
