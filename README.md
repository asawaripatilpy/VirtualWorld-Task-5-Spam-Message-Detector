# Spam Message Detection Web Application

## VirtualWorks AI/ML Internship – Task 5

### Project Overview

This project deploys a previously trained Spam Message Detection Machine Learning model as an interactive web application using **Gradio**.

Users can enter a text message and receive a prediction indicating whether the message is Spam or Not Spam.

The application reuses the trained model and TF-IDF vectorizer developed in Task 2.

### Objectives

- Deploy a trained Machine Learning model as a web application.
- Integrate the saved spam classification model.
- Use TF-IDF vectorization for text processing.
- Validate user input.
- Display predictions through an interactive interface.
- Document the model using a Model Card.

### Technologies Used

- Python
- Gradio
- NumPy
- Scikit-learn
- Joblib
- TF-IDF Vectorization

### Project Structure

```text
Task-5/
│
├── gradio_app/
│   ├── app.py
│   ├── requirements.txt
│   ├── train_and_save.py
│   │
│   ├── model/
│   │   ├── spam_model.pkl
│   │   └── tfidf_vectorizer.pkl
│   │
│   └── screenshots/
│       ├── working.png
│       └── invalid.png
│
├── streamlit_app/
├── model_card_template.md
├── README.md
├── README.txt
├── screenshots_checklist.md
└── .gitignore
```

### Features

1. Accepts text messages from users.
2. Predicts Spam or Not Spam.
3. Validates empty input.
4. Handles invalid input with helpful messages.
5. Displays clear prediction results.
6. Uses a previously trained Machine Learning model.

### Installation

Clone the repository and navigate to the project directory.

Install the required dependencies:

```bash
pip install -r gradio_app/requirements.txt
```

### Run the Application

```bash
python gradio_app/app.py
```

The Gradio application will provide a local web interface in your browser.

---

## Model Card

### 1. Model Details

**Model Name:** Spam Message Detection Model

**Task:** Binary Text Classification

**Framework:** Scikit-learn

**Feature Extraction:** TF-IDF Vectorizer

**Model:** Previously trained classifier from Task 2.

### 2. Intended Use

The model is designed to classify SMS messages into two categories:

- Spam
- Not Spam (Ham)

It is intended for educational demonstrations and learning purposes.

### 3. Dataset

Dataset: SMS Spam Collection.

Dataset Source: [Insert the actual dataset source used in Task 2.]

The dataset contains SMS messages labelled as Spam or Ham.

### 4. Evaluation Results

Add the actual evaluation metrics from your Task 2 model:

| Metric | Result |
|---|---|
| Accuracy | [Actual result] |
| Precision | [Actual result] |
| Recall | [Actual result] |
| F1-score | [Actual result] |

### 5. Limitations

1. The model may incorrectly classify messages containing unfamiliar words or expressions.
2. New slang, spelling variations and evolving spam techniques may reduce prediction accuracy.
3. Predictions depend on the quality and diversity of the training dataset.

### 6. Ethical Considerations

The application should be used as an educational demonstration. Its predictions should not be treated as guaranteed spam detection or used as the sole basis for important decisions.

---

## Application Screenshots

### Working Prediction

![Working Prediction](gradio_app/screenshots/working.png)

### Invalid Input Validation

![Invalid Input](gradio_app/screenshots/invalid.png)

---

## Conclusion

This project demonstrates the deployment of a Machine Learning text classification model through an interactive Gradio web application.

It integrates a previously trained spam detection model, provides user-friendly predictions and documents the model's intended use, evaluation and limitations.

**Internship:** VirtualWorks AI/ML Internship

**Task:** Task 5 – Deploy Your Model as a Web App with a Model Card

**Programming Language:** Python
