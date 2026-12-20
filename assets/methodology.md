# Methodology diagrams

```mermaid
flowchart TD
  A[Validated CSV] --> B[Normalize]
  B --> C[Stratified train/test split]
  C --> D[Fit TF-IDF + Logistic Regression]
  C --> E[Held-out test]
  D --> E
  E --> F[Metrics and confusion matrix]
```
