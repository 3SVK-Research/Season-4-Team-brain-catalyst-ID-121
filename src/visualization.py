"""Small matplotlib/streamlit-compatible chart helpers."""
import pandas as pd
import matplotlib.pyplot as plt


def distribution_chart(frame: pd.DataFrame, column: str):
    counts = frame[column].value_counts()
    fig, ax = plt.subplots(figsize=(6, 4))
    counts.plot(kind="bar", ax=ax)
    ax.set_xlabel(column)
    ax.set_ylabel("Count")
    fig.tight_layout()
    return fig
