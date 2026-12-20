# Installation

Browser-only Google Colab workflow:

```python
!git clone https://github.com/3SVK-Research/Season-4-Team-brain-catalyst-ID-121.git
%cd Season-4-Team-brain-catalyst-ID-121
!pip install -r requirements.txt
!python -m src.run_experiment
!streamlit run src/app.py
```

In Colab, Streamlit may require a tunnel such as Colab's port proxy or `streamlit` + `localtunnel`; do not expose private messages to an external tunnel.

Optional Adaption variables belong in a private Colab secret or environment:

```text
ADAPTATION_BASE_URL=<account-provided documented API base>
ADAPTATION_API_KEY=<account-provided key>
```

