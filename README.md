# Spam Message Detection Web Application

## VirtualWorks AI/ML Internship – Task 5

### Project Overview

This project deploys a trained Spam Message Detection Machine Learning model as an interactive web application using Streamlit.

Users can enter a text message and receive a prediction indicating whether the message is Spam or Not Spam.

### Objectives

- Deploy a trained Machine Learning model as a web application.
- Integrate the saved spam classification model.
- Use TF-IDF vectorization for text processing.
- Validate user input.
- Display predictions through an interactive interface.
- Document the model using a Model Card.

### Technologies Used

- Python
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib
- TF-IDF Vectorization

### Project Structure

```text
Task-5/
├── model/
│   ├── spam_model.pkl
│   └── tfidf_vectorizer.pkl
├── streamlit_app/
│   ├── app.py
│   └── requirements.txt
├── gradio_app/
├── screenshots/
│   ├── working.png
│   └── invalid.png
├── model_card_template.md
├── README.md
├── README.txt
└── screenshots_checklist.md
```

### Features

1. Accepts text messages from users.
2. Predicts Spam or Not Spam.
3. Validates empty input.
4. Handles excessively long messages.
5. Displays clear prediction messages.
6. Uses a previously trained Machine Learning model.

### Installation

Clone the repository and navigate to the project directory.

Install the required dependencies:

```bash
pip install -r streamlit_app/requirements.txt
```

### Run the Application

```bash
cd streamlit_app
streamlit run app.py
```

The application will open in your web browser.

### Model Card

The model documentation is provided in `model_card_template.md`, including its purpose, dataset, architecture, evaluation, limitations and intended use.

### Screenshots

Screenshots of successful predictions and invalid-input handling are available in the `screenshots` folder.
## Application Screenshots

### Working Prediction

![Working Prediction](screenshots/working.png)

### Invalid Input Validation

![Invalid Input](screenshots/invalid.png)

### Conclusion

This project demonstrates the deployment of a Machine Learning text classification model using Streamlit. It connects a trained spam detection model with an interactive web interface and documents the model's intended use and limitations.

**Internship:** VirtualWorks AI/ML Internship

**Task:** Task 5 – Deploy Your Model as a Web App with a Model Card

**Programming Language:** Python