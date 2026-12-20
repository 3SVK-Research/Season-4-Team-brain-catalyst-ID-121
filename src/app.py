"""Browser-first Streamlit demonstration."""
import json
from pathlib import Path
import sys

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from src.config import MODEL_PATH, DATA_PATH
    from src.dataset_pipeline import dataset_quality_report
    from src.explainability import safety_guidance
    from src.risk_engine import load_model, predict
else:
    from .config import MODEL_PATH, DATA_PATH
    from .dataset_pipeline import dataset_quality_report
    from .explainability import safety_guidance
    from .risk_engine import load_model, predict

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import numpy as np

st.set_page_config(page_title="VaaniShield AI", page_icon="🛡️", layout="wide")
st.title("VaaniShield AI")
st.caption("Adaptive, explainable multilingual scam-risk research prototype")

page = st.sidebar.radio("Navigate", [
    "Home", "Message analysis", "Dataset insights",
    "Model performance", "Adaption evidence", "Methodology",
])

if page == "Home":
    st.markdown("""
    **VaaniShield** provides decision-support for suspicious communication in English,
    Telugu, and Telugu-English code-mixed text. Predictions are not proof of fraud.
    """)
    st.info("No message is stored by this app. Run the experiment locally to create the model.")

elif page == "Message analysis":
    message = st.text_area("Enter a synthetic or user-provided message", height=150)
    if st.button("Analyze", type="primary"):
        if not message.strip():
            st.warning("Enter a message.")
        elif not MODEL_PATH.exists():
            st.warning("Model not found. Run `python -m src.run_experiment` first.")
        else:
            try:
                result = predict(load_model(MODEL_PATH), message)
            except Exception as exc:
                st.error(str(exc))
            else:
                c1, c2, c3 = st.columns(3)
                c1.metric("Prediction", result["label"])
                c2.metric("Confidence", f"{result['confidence']:.1%}")
                c3.metric("Language", result["language"])
                st.write("**Suspicious indicators:**", ", ".join(result["indicators"]) or "none detected")
                st.write("**Safety precautions:**")
                for item in safety_guidance(result["label"], result["indicators"]):
                    st.write(f"- {item}")
                st.caption(result["disclaimer"])

elif page == "Dataset insights":
    frame = pd.read_csv(DATA_PATH)
    report = dataset_quality_report(frame)
    c1, c2 = st.columns(2)
    c1.bar_chart(frame["language"].value_counts())
    c2.bar_chart(frame["label"].value_counts())
    st.json(report)

elif page == "Model performance":
    result_path = Path(__file__).resolve().parents[1] / "experiments" / "baseline_results.json"
    if result_path.exists():
        payload = json.loads(result_path.read_text(encoding="utf-8"))
        if payload.get("status") == "executed":
            candidates = payload["candidate_models"]
            comparison = pd.DataFrame({
                name: {
                    "accuracy": metrics["accuracy"],
                    "macro_f1": metrics["macro_f1"],
                } for name, metrics in candidates.items()
            }).T
            st.subheader("Candidate comparison")
            st.bar_chart(comparison)
            st.caption(f"Selected model: {payload['selected_model']}")
            selected = payload["selected_metrics"]
            st.metric("Held-out accuracy", f"{selected['accuracy']:.1%}")
            cm = np.asarray(selected["confusion_matrix"])
            fig, ax = plt.subplots()
            ax.imshow(cm)
            ax.set_xticks(range(len(selected["labels"])), selected["labels"])
            ax.set_yticks(range(len(selected["labels"])), selected["labels"])
            for i in range(cm.shape[0]):
                for j in range(cm.shape[1]):
                    ax.text(j, i, cm[i, j], ha="center", va="center")
            ax.set_xlabel("Predicted")
            ax.set_ylabel("Actual")
            st.pyplot(fig)
            st.json(selected)
        else:
            st.warning("Baseline results are PENDING.")
    else:
        st.warning("Run the baseline experiment to generate results.")

elif page == "Adaption evidence":
    st.markdown("""
    Adaption is optional. No SDK endpoints or successful requests are assumed.
    Configure `ADAPTATION_BASE_URL` and `ADAPTATION_API_KEY` only for an account-provided,
    documented integration. Independent local dataset checks and experiments remain available.
    """)

elif page == "Methodology":
    st.markdown("""
    1. Normalize text and replace URLs.
    2. Detect scripts conservatively.
    3. Train TF-IDF + Logistic Regression with a fixed seed.
    4. Evaluate on a held-out stratified split.
    5. Provide heuristic indicators and safety guidance.
    """)
