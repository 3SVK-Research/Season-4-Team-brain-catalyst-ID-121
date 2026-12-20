# Source modules

- `config.py`: paths and experiment defaults
- `preprocessing.py`: Unicode and URL normalization
- `language_detection.py`: conservative script/Latin detection
- `baseline_model.py`: TF-IDF + Logistic Regression pipeline
- `risk_engine.py`: local prediction interface
- `explainability.py`: indicator heuristics and safety guidance
- `dataset_pipeline.py`: dataset validation and quality reporting
- `evaluation.py`: held-out metrics
- `adaption_client.py`: optional account-configured REST adapter
- `app.py`: Streamlit interface
- `run_experiment.py`: reproducible baseline runner

