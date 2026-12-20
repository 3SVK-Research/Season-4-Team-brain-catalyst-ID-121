"""Central project configuration."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "sample_messages.csv"
MODEL_PATH = PROJECT_ROOT / "models" / "vaanishield.joblib"
RANDOM_SEED = 42
TEST_SIZE = 0.25
