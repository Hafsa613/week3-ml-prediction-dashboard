import streamlit as st
import pandas as pd
import joblib

# Load model
model = joblib.load("models/best_model.pkl")

# Load dataset
df = pd.read_csv("dataset.csv")

st.set_page_config(page_title="Student Performance Prediction", layout="wide")

st.title("Student Performance Prediction Dashboard")

st.header("Project Overview")
st.write("""
This dashboard predicts whether a student will **Pass** or **Fail**
based on their information using a Random Forest Machine Learning model.
""")

st.header("Dataset Summary")
st.write(df.head())
st.write("Dataset Shape:", df.shape)

st.header("Enter Student Information")

gender = st.selectbox("Gender", ["female", "male"])

race = st.selectbox(
    "Race/Ethnicity",
    ["group A", "group B", "group C", "group D", "group E"]
)

parent = st.selectbox(
    "Parental Level of Education",
    [
        "associate's degree",
        "bachelor's degree",
        "high school",
        "master's degree",
        "some college",
        "some high school"
    ]
)

lunch = st.selectbox(
    "Lunch",
    ["free/reduced", "standard"]
)

prep = st.selectbox(
    "Test Preparation Course",
    ["completed", "none"]
)

math = st.slider("Math Score", 0, 100, 50)
reading = st.slider("Reading Score", 0, 100, 50)
writing = st.slider("Writing Score", 0, 100, 50)

# Manual encoding
gender_map = {
    "female": 0,
    "male": 1
}

race_map = {
    "group A": 0,
    "group B": 1,
    "group C": 2,
    "group D": 3,
    "group E": 4
}

parent_map = {
    "associate's degree": 0,
    "bachelor's degree": 1,
    "master's degree": 3,
    "some college": 4,
    "high school": 2,
    "some high school": 5
}

lunch_map = {
    "free/reduced": 0,
    "standard": 1
}

prep_map = {
    "completed": 0,
    "none": 1
}

if st.button("Predict"):

    input_data = pd.DataFrame([[
        gender_map[gender],
        race_map[race],
        parent_map[parent],
        lunch_map[lunch],
        prep_map[prep],
        math,
        reading,
        writing
    ]], columns=[
        "gender",
        "race/ethnicity",
        "parental level of education",
        "lunch",
        "test preparation course",
        "math score",
        "reading score",
        "writing score"
    ])

    prediction = model.predict(input_data)

    st.subheader("Prediction Result")

    if prediction[0] == "Pass":
        st.success("Student is predicted to PASS")
    else:
        st.error("Student is predicted to FAIL")

st.header("Model Performance")
st.write("Decision Tree Accuracy: 98.5%")
st.write("Random Forest Accuracy: 99.5%")
st.success("Best Model: Random Forest")