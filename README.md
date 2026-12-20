# VaaniShield AI

VaaniShield is a reproducible, browser-first research prototype for scam-risk classification in English, Telugu, and Telugu-English code-mixed text. The repository is designed for manual submission and Colab execution; it does not upload data or code to GitHub.

## Quick start (Google Colab)

```python
!git clone https://github.com/3SVK-Research/Season-4-Team-brain-catalyst-ID-121.git
%cd Season-4-Team-brain-catalyst-ID-121
!pip install -r requirements.txt
!python -m src.run_experiment
!streamlit run src/app.py
```

The basic application works without an Adaption account or API key.

## Repository status

- Core TF-IDF/Logistic Regression baseline: implemented
- Synthetic, ethically safe demonstration dataset: included
- Streamlit interface: implemented
- Optional Adaption REST integration: implemented with a configurable base URL; no SDK or endpoint is assumed
- Experimental results: generated locally when the experiment is run; repository JSON templates remain `PENDING`

See [docs/installation.md](docs/installation.md), [docs/research_methodology.md](docs/research_methodology.md), and [paper.md](paper.md).

