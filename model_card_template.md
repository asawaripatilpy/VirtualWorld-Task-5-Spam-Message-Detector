
# Model Card: Spam Message Detection

## 1. Model Overview

**Model Name:** Spam Message Detection Model

**Task:** Binary Text Classification

**Internship:** VirtualWorks AI/ML Internship

**Task:** Task 5 - Model Deployment

## 2. Model Purpose

The model classifies text messages into two categories:
- Spam
- Not Spam (Ham)

It helps identify potentially unwanted or fraudulent messages.

## 3. Dataset

**Dataset File:** sms_messages.csv

The dataset contains text messages and their corresponding spam or ham labels.

The dataset was used for training and evaluating the spam detection model in Task 2.

## 4. Model Architecture

The system uses:
- Text preprocessing
- TF-IDF Vectorization
- Trained Machine Learning Classification Model

The TF-IDF vectorizer converts text messages into numerical features before classification.

## 5. Evaluation Metrics

Use the actual evaluation results from Task 2.

- Accuracy: Copy your actual result
- Precision: Copy your actual result
- Recall: Copy your actual result
- F1-score: Copy your actual result

Do not report unverified performance values.

## 6. Intended Use

- Educational demonstrations.
- Identifying potentially unwanted SMS messages.
- Learning text classification and machine learning deployment.

## 7. Limitations

- The model may incorrectly classify some messages.
- New spam patterns may not be recognised.
- Performance depends on the training dataset.
- The model may not understand every language or context.

## 8. Ethical Considerations

The model should not be used as the only method for making security decisions.

Users should independently verify suspicious messages and avoid sharing sensitive information.

## 9. Deployment

The model is integrated into a Streamlit web application.

Users can enter a message and receive a spam classification.

## 10. Developer

VirtualWorks AI/ML Internship Participant
