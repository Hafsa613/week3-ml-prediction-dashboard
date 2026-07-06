# Student Performance Prediction Dashboard

## Objective

This project predicts whether a student will Pass or Fail using Machine Learning. The application is built with Streamlit and uses a Random Forest Classifier.


## Dataset

Student Performance in Exams Dataset

Features:
- Gender
- Race/Ethnicity
- Parental Level of Education
- Lunch
- Test Preparation Course
- Math Score
- Reading Score
- Writing Score

Target:
- Result (Pass/Fail)


## Data Preprocessing

- Loaded dataset using Pandas
- Checked missing values
- Created Result column
- Encoded categorical features
- Split dataset into training and testing sets


## Machine Learning Models

- Decision Tree Classifier
- Random Forest Classifier


## Model Performance

Decision Tree Accuracy: **98.5%**

Random Forest Accuracy: **99.5%**

Best Model: **Random Forest**


## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Matplotlib

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Application

```bash
streamlit run app.py
```


## Project Structure

week3-ml-prediction-dashboard/
│
├── app.py
├── dataset.csv
├── requirements.txt
├── README.md
│
├── models/
│   ├── best_model.pkl
│   └── encoder.pkl
│
├── notebooks/
│   └── model_training.ipynb
│
└── assets/
    └── screenshots/
```


Hafsa Sajid