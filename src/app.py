"""Browser-first Streamlit demonstration for VaaniShield AI."""
import json
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st


# Streamlit executes this file as a script, while tests and modules may import
# it as src.app. Add the repository root explicitly for both launch modes.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from src.config import DATA_PATH, MODEL_PATH
from src.dataset_pipeline import dataset_quality_report, validate_dataset
from src.explainability import safety_guidance
from src.risk_engine import load_model, predict


st.set_page_config(
    page_title="VaaniShield AI",
    page_icon="🛡️",
    layout="wide",
)


@st.cache_data(ttl=3600, show_spinner=False)
def load_dataset() -> pd.DataFrame:
    if not DATA_PATH.is_file():
        raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")
    frame = pd.read_csv(DATA_PATH)
    errors = validate_dataset(frame)
    if errors:
        raise ValueError("Dataset validation failed: " + "; ".join(errors))
    return frame


@st.cache_resource(show_spinner="Training VaaniShield model...")
def get_model():
    try:
        if MODEL_PATH.is_file():
            try:
                return load_model(MODEL_PATH)
            except Exception:
                # The model may be an incomplete or incompatible deployment artifact.
                MODEL_PATH.unlink(missing_ok=True)

        if not DATA_PATH.is_file():
            raise FileNotFoundError(f"Dataset not found: {DATA_PATH}")

        from src.run_experiment import main as train

        train()
        if not MODEL_PATH.is_file():
            raise FileNotFoundError(f"Training completed but model was not created: {MODEL_PATH}")
        return load_model(MODEL_PATH)
    except Exception as exc:
        raise RuntimeError(f"Model preparation failed: {exc}") from exc


try:
    dataset = load_dataset()
except Exception as exc:
    st.error(f"Unable to load the dataset. {exc}")
    st.stop()

try:
    model = get_model()
except Exception as exc:
    st.error(str(exc))
    st.stop()


st.title("VaaniShield AI")
st.caption("Adaptive, explainable multilingual scam-risk research prototype")

page = st.sidebar.radio("Navigate", [
    "Home",
    "Message analysis",
    "Dataset insights",
    "Model performance",
    "Adaption evidence",
    "Methodology",
])

if page == "Home":
    st.markdown("""
    **VaaniShield** provides decision-support for suspicious communication in English,
    Telugu, and Telugu-English code-mixed text. Predictions are not proof of fraud.
    """)
    st.info("No message is stored by this app. The basic app requires no API key.")

elif page == "Message analysis":
    message = st.text_area("Enter a synthetic or user-provided message", height=150)
    if st.button("Analyze", type="primary"):
        if not message.strip():
            st.warning("Enter a message.")
        else:
            try:
                result = predict(model, message)
            except Exception as exc:
                st.error(f"Unable to analyze the message. {exc}")
            else:
                c1, c2, c3 = st.columns(3)
                c1.metric("Prediction", result["label"])
                c2.metric("Confidence", f"{result['confidence']:.1%}")
                c3.metric("Language", result["language"])
                st.write(
                    "**Suspicious indicators:**",
                    ", ".join(result["indicators"]) or "none detected",
                )
                st.write("**Safety precautions:**")
                for item in safety_guidance(result["label"], result["indicators"]):
                    st.write(f"- {item}")
                st.caption(result["disclaimer"])

elif page == "Dataset insights":
    report = dataset_quality_report(dataset)
    c1, c2 = st.columns(2)
    c1.bar_chart(dataset["language"].value_counts())
    c2.bar_chart(dataset["label"].value_counts())
    st.json(report)

elif page == "Model performance":
    result_path = PROJECT_ROOT / "experiments" / "baseline_results.json"
    if result_path.is_file():
        try:
            payload = json.loads(result_path.read_text(encoding="utf-8"))
        except Exception as exc:
            st.error(f"Unable to read experiment results: {exc}")
        else:
            if payload.get("status") == "executed":
                candidates = payload.get("candidate_models", {})
                if candidates:
                    comparison = pd.DataFrame({
                        name: {
                            "accuracy": metrics["accuracy"],
                            "macro_f1": metrics["macro_f1"],
                        }
                        for name, metrics in candidates.items()
                    }).T
                    st.subheader("Candidate comparison")
                    st.bar_chart(comparison)
                st.caption(f"Selected model: {payload.get('selected_model', 'not recorded')}")
                selected = payload.get("selected_metrics")
                if selected:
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
        st.warning("No experiment results file is available.")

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
    3. Train TF-IDF and compare lightweight classifiers with a fixed seed.
    4. Evaluate on a held-out stratified split.
    5. Provide heuristic indicators and safety guidance.
    """)
