
import streamlit as st
import joblib
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="Spam Message Detector",
    page_icon="📩",
    layout="centered"
)

# Model paths
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = BASE_DIR / "model" / "spam_model.pkl"
VECTORIZER_PATH = BASE_DIR / "model" / "tfidf_vectorizer.pkl"

# Load saved model and vectorizer
@st.cache_resource
def load_artifacts():
    model = joblib.load(MODEL_PATH)
    vectorizer = joblib.load(VECTORIZER_PATH)
    return model, vectorizer


st.title("📩 Spam Message Detector")

st.write(
    "Enter a message below to check whether "
    "it is Spam or Not Spam using Machine Learning."
)

st.divider()

# Check model files
if not MODEL_PATH.exists() or not VECTORIZER_PATH.exists():
    st.error(
        "Model files not found. Please check the model folder."
    )
    st.stop()

model, vectorizer = load_artifacts()

# Message input
message = st.text_area(
    "Enter your message:",
    placeholder="Example: Congratulations! You have won a free prize...",
    height=150
)

MAX_LENGTH = 5000

if st.button("Check Message", type="primary"):

    if not message.strip():
        st.warning("Please enter a message before checking.")

    elif len(message) > MAX_LENGTH:
        st.warning(
            "Message is too long. Please enter a message "
            "containing no more than 5000 characters."
        )

    else:
        try:
            # Transform message using saved vectorizer
            transformed_message = vectorizer.transform(
                [message.strip()]
            )

            # Predict message category
            prediction = model.predict(
                transformed_message
            )[0]

            prediction_text = str(prediction).strip().lower()

            if prediction_text in ("spam", "1", "true"):
                st.error("🚨 Prediction: SPAM MESSAGE")

            elif prediction_text in ("ham", "not spam", "0", "false"):
                st.success("✅ Prediction: NOT SPAM")

            else:
                st.info(
                    f"Model prediction: {prediction}"
                )

        except Exception as error:
            st.error(
                "Unable to process this message. "
                "Please check the input and model files."
            )
            st.exception(error)

st.divider()

st.caption(
    "Machine Learning project | VirtualWorks AI/ML Internship | Task 5"
)
