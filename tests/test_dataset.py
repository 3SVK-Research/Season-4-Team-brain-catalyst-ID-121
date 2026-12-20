import pandas as pd
from src.dataset_pipeline import validate_dataset, dataset_quality_report


def test_included_dataset_valid():
    frame = pd.read_csv("data/sample_messages.csv")
    assert not validate_dataset(frame)
    report = dataset_quality_report(frame)
    assert report["rows"] == len(frame)
