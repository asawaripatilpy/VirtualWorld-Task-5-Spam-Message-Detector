VirtualWorks AI & Machine Learning internship
Task 5: Deploy Your Model as a Web App with a Model Card
============================================================

A working app template (Gradio or Streamlit) for the spam model, a model card template and a
screenshot checklist.

WHAT IS INSIDE
--------------
- gradio_app/app.py
    A small Gradio app for the spam model with input checks and examples. Works locally, in
    Colab or on Hugging Face Spaces.
- gradio_app/requirements.txt
    Packages the app needs (pip install -r requirements.txt).
- gradio_app/train_and_save.py
    Trains the Task 2 spam model on sms_messages.csv and saves model.joblib for the app.
- model_card_template.md
    A model card to fill in for your README: purpose, data, metrics, limitations, where it
    should not be used.
- screenshots_checklist.md
    What the two screenshots must show and how to take them.
- streamlit_app/app.py
    The same app in Streamlit, if you prefer it.
- streamlit_app/requirements.txt
    Packages for the Streamlit version.

HOW TO USE THESE FILES
----------------------
1. Pick your model. If it is the Task 2 spam model: copy sms_messages.csv into gradio_app/,
   run python train_and_save.py, then python app.py.
2. For another model (Iris, MNIST, recommender), keep the structure: load the saved model
   once, check the input, then predict.
3. Fill in model_card_template.md and put it in your README with requirements.txt and two
   screenshots (one with an invalid input).
4. Test a fresh install: make a new virtual environment and run pip install -r
   requirements.txt.

GOOD TO KNOW
------------
- Optional: Hugging Face Spaces can host the Gradio app; add the live link to your README.
- A model saved with one scikit-learn version may not load with another: train and run with
  the same requirements.txt.

These files were made by VirtualWorks for internship practice. You may use them in this
task and show your finished work in your portfolio.
