
"""Train and save the spam detection model."""

from pathlib import Path
import joblib
import pandas as pd

from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "sms_messages.csv"
MODEL_DIR = BASE_DIR / "model"
MODEL_PATH = MODEL_DIR / "model.joblib"

# Check dataset
if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"Dataset not found: {DATA_PATH}"
    )

# Load dataset
df = pd.read_csv(DATA_PATH)

# Check required columns
if not {"message", "label"}.issubset(df.columns):
    raise ValueError(
        "Dataset must contain 'message' and 'label' columns."
    )

df = df.dropna(subset=["message", "label"])

X = df["message"].astype(str)
y = df["label"].astype(str)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    stratify=y,
    random_state=42
)

# Build TF-IDF + Logistic Regression pipeline
model = make_pipeline(
    TfidfVectorizer(lowercase=True),
    LogisticRegression(max_iter=2000)
)

# Train
model.fit(X_train, y_train)

# Evaluate
predictions = model.predict(X_test)

print("Model Evaluation:")
print(classification_report(y_test, predictions, digits=3))

# Save model
MODEL_DIR.mkdir(parents=True, exist_ok=True)
joblib.dump(model, MODEL_PATH)

print(f"Model saved successfully: {MODEL_PATH}")
