# VaaniShield: An Adaptive, Explainable and Multilingual Artificial Intelligence Framework for Digital Scam Detection in Telugu-English Code-Mixed Communication

**Team:** Brain Catalyst (ID 121)  
**Author:** Kommavarapu Kameswari Sreevalli, Vignan's Institute of Management and Technology for Women, Telangana

## Abstract
VaaniShield is a reproducible research prototype for scam-risk decision support across English, Telugu, and Telugu-English code-mixed text. It combines Unicode-aware normalization, script-based language grouping, TF-IDF features, Logistic Regression, heuristic indicator explanations, and a privacy-conscious Streamlit interface. An included synthetic dataset supports development and demonstration. No real-world performance or Adaption result is claimed: experiments and account-specific Adaption use remain pending until executed. The repository also documents an optional, account-configured REST integration without assuming unsupported SDK endpoints.

**Keywords:** scam detection, code-mixing, Telugu, explainable AI, text classification, adaptive data

## 1. Introduction
Digital fraud increasingly occurs in short informal messages and regional code-mixed communication. English-centric approaches may miss Telugu scripts or Romanized Telugu and can over-generalize simple keyword rules.

## 2. Problem Statement and Research Question
Can a lightweight, reproducible preprocessing and classification workflow provide useful scam-risk decision support across English, Telugu, and Telugu-English code-mixed communication? This work evaluates whether a TF-IDF baseline is a defensible starting point; it does not claim real-world readiness.

## 3. Objectives
- Provide an inspectable baseline.
- Separate language labels from model labels.
- Preserve privacy and avoid external actions.
- Document a synthetic dataset.
- Provide optional Adaption integration that remains disabled without credentials.

## 4. Literature Review and Gap
Prior work has applied TF-IDF and linear classifiers to scam/spam detection and multilingual/ code-mixed NLP has used script-aware preprocessing and character or subword features. The specific gap for this submission is a transparent, browser-first Telugu-English code-mixed demonstration whose limitations and synthetic status are explicit. This prototype does not claim a novel architecture beyond an applied combination.

## 5. Methodology
Messages are Unicode-normalized, URLs are replaced, punctuation is removed, and text is vectorized using word (1,2)-grams. A Logistic Regression classifier uses balanced class weights and fixed seed 42. A stratified 25% held-out split evaluates the baseline.

## 6. Architecture
See `assets/architecture.md`.

## 7. Dataset
The included dataset is fully synthetic and team-authored. It is not a real-world corpus or benchmark. Fields, provenance, licenses, and limitations are documented in `data/`. The repository does not collect or store private messages.

## 8. Adaption Integration
The public Adaption site describes adaptive data and AutoScientist capabilities. No verified public SDK contract or account-specific endpoint was supplied, so the project uses a configurable REST adapter and makes no successful request or experiment claim. Independent experiments remain possible. Account-provided API details can be documented and used by the team; outputs must be recorded rather than invented.

## 9. Experimental Setup
Run `python -m src.run_experiment`. Metrics include accuracy, balanced accuracy, weighted/macro precision, recall, F1, and confusion matrix. Baseline results are PENDING until execution.

## 10. Results
No experimental numeric result is claimed in this repository. `experiments/baseline_results.json` is PENDING until the baseline is executed locally.

## 11. Explainability and Safety
Indicators are simple text heuristics and are not causal explanations. The interface reports prediction, confidence, detected language, indicators, and safety guidance. It warns that output is not proof of fraud.

## 12. Ethics, Privacy and Security
No raw message persistence is enabled by the app. Future collection needs informed consent, minimization, licenses, access control, fairness review, and secure secret management.

## 13. Limitations and Future Work
The dataset is small and synthetic; Romanization handling is incomplete; the confidence is not calibrated; and language-specific and robustness evaluations remain to be executed on suitable licensed data. Future work may add character n-grams, calibrated probabilities, transliteration-aware matching, robustness tests, and a larger ethically collected corpus.

## 14. Conclusion
VaaniShield provides an inspectable lightweight baseline and responsible demonstration rather than a validated fraud detection service.

## References
1. Scikit-learn developers. *TfidfVectorizer*, *LogisticRegression*, and model-selection documentation. https://scikit-learn.org/
2. Streamlit. *Streamlit documentation*. https://docs.streamlit.io/
3. Adaption Labs. *Adaptive Data and Adaptive Intelligence product pages*. https://adaptionlabs.ai/
4. Pedregosa et al., “Scikit-learn: Machine Learning in Python,” JMLR 12, 2011.
5. Chakravarthi et al., research on code-mixed Dravidian language processing; consult venue-prepared citations before submission rather than inserting unverifiable details.

References are to credible sources. The last entry is intentionally not presented as a specific published result.
