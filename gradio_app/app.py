
"""Spam Message Detector - Gradio Web Application"""

from pathlib import Path

import gradio as gr
import joblib

# Locate the Task-5 root directory
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "model"

MODEL_PATH = MODEL_DIR / "spam_model.pkl"
VECTORIZER_PATH = MODEL_DIR / "tfidf_vectorizer.pkl"

# Verify saved files
if not MODEL_PATH.exists():
    raise FileNotFoundError(f"Model not found: {MODEL_PATH}")

if not VECTORIZER_PATH.exists():
    raise FileNotFoundError(f"Vectorizer not found: {VECTORIZER_PATH}")

# Load existing Task 2 model and vectorizer
model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)


def predict(message: str) -> str:

    message = (message or "").strip()

    if not message:
        return "Please enter a message first."

    if len(message) > 1000:
        return "Message is too long. Maximum 1000 characters."

    # Transform text using the saved TF-IDF vectorizer
    transformed_message = vectorizer.transform([message])

    # Predict using the trained model
    prediction = model.predict(transformed_message)[0]
    label = str(prediction).strip().lower()

    if label == "spam":
        result = "🚨 SPAM MESSAGE DETECTED"
    elif label in ["ham", "not spam"]:
        result = "✅ THIS MESSAGE IS NOT SPAM"
    else:
        result = f"Prediction: {prediction}"

    # Display confidence when supported
    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(transformed_message)[0]
        confidence = max(probabilities) * 100
        result += f"\nConfidence: {confidence:.2f}%"

    return result


demo = gr.Interface(
    fn=predict,
    inputs=gr.Textbox(
        lines=4,
        label="Enter SMS Message",
        placeholder="Type your message here..."
    ),
    outputs=gr.Textbox(label="Prediction Result"),
    title="📩 Smart Spam Message Detector",
    description="Machine Learning based SMS Spam Detection using TF-IDF.",
    examples=[
        ["Congratulations! You won a free prize. Claim now!"],
        ["Hey, are we meeting for lunch today?"],
        [""]
    ]
)


if __name__ == "__main__":
    demo.launch()
