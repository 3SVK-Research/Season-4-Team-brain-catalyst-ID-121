# Research Methodology

The baseline addresses three-way language coverage and binary risk classification. Text is Unicode-normalized, URLs are replaced, TF-IDF word n-grams are computed, and Logistic Regression is trained with a fixed seed and stratified held-out split. Script/Latin heuristics label English, Telugu, code-mixed, or other.

The synthetic dataset is used for implementation and smoke evaluation, not scientific validation. Actual language-specific and robustness claims require larger independently collected and licensed data.

