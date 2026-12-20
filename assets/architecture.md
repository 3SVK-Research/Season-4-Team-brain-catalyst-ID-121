# Architecture

```mermaid
flowchart LR
  A[Message] --> B[Normalize]
  B --> C[Language detection]
  B --> D[TF-IDF]
  D --> E[Logistic regression]
  E --> F[Risk and probability]
  B --> G[Indicator heuristics]
  G --> H[Safety guidance]
  F --> I[Streamlit UI]
  H --> I
  J[Optional Adaption REST] -. account-configured .-> K[External experiment evidence]
```

