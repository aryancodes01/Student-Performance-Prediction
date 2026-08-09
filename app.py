import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

# -----------------------------
# Load dataset
# -----------------------------
data = pd.read_csv("Student_performance_data _ 2.csv")

# -----------------------------
# Prepare data
# -----------------------------
X = data.drop(["StudentID", "GPA"], axis=1)
y = data["GPA"]

# -----------------------------
# Train the same model
# -----------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = LinearRegression()
model.fit(X_train, y_train)

# -----------------------------
# Streamlit page
# -----------------------------
st.set_page_config(
    page_title="Student Performance Predictor",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Student Performance Predictor")
st.write("Enter the student's information below to predict GPA.")

st.divider()

# -----------------------------
# Student Information
# -----------------------------
st.header("📋 Student Information")

age = st.slider(
    "Age",
    min_value=15,
    max_value=18,
    value=17
)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

ethnicity = st.selectbox(
    "Ethnicity",
    [
        "Caucasian",
        "African American",
        "Asian",
        "Other"
    ]
)

parental_education = st.selectbox(
    "Parental Education",
    [
        "None",
        "High School",
        "Some College",
        "Bachelor's",
        "Higher"
    ]
)

study_time = st.slider(
    "Weekly Study Time (hours)",
    min_value=0.0,
    max_value=20.0,
    value=10.0,
    step=0.5
)

absences = st.slider(
    "Number of Absences",
    min_value=0,
    max_value=29,
    value=5
)

tutoring = st.selectbox(
    "Tutoring",
    ["No", "Yes"]
)

parental_support = st.selectbox(
    "Parental Support",
    [
        "None",
        "Low",
        "Moderate",
        "High",
        "Very High"
    ]
)

extracurricular = st.selectbox(
    "Extracurricular Activities",
    ["No", "Yes"]
)

sports = st.selectbox(
    "Sports",
    ["No", "Yes"]
)

music = st.selectbox(
    "Music",
    ["No", "Yes"]
)

volunteering = st.selectbox(
    "Volunteering",
    ["No", "Yes"]
)

grade_class = st.selectbox(
    "Grade Class",
    ["A", "B", "C", "D", "F"]
)

# -----------------------------
# Convert user input to dataset codes
# -----------------------------

gender_value = {
    "Male": 0,
    "Female": 1
}[gender]

ethnicity_value = {
    "Caucasian": 0,
    "African American": 1,
    "Asian": 2,
    "Other": 3
}[ethnicity]

parental_education_value = {
    "None": 0,
    "High School": 1,
    "Some College": 2,
    "Bachelor's": 3,
    "Higher": 4
}[parental_education]

tutoring_value = {
    "No": 0,
    "Yes": 1
}[tutoring]

parental_support_value = {
    "None": 0,
    "Low": 1,
    "Moderate": 2,
    "High": 3,
    "Very High": 4
}[parental_support]

extracurricular_value = {
    "No": 0,
    "Yes": 1
}[extracurricular]

sports_value = {
    "No": 0,
    "Yes": 1
}[sports]

music_value = {
    "No": 0,
    "Yes": 1
}[music]

volunteering_value = {
    "No": 0,
    "Yes": 1
}[volunteering]

grade_class_value = {
    "A": 0,
    "B": 1,
    "C": 2,
    "D": 3,
    "F": 4
}[grade_class]

# -----------------------------
# Prediction
# -----------------------------
st.divider()

if st.button("🔮 Predict GPA", use_container_width=True):

    input_data = pd.DataFrame({
        "Age": [age],
        "Gender": [gender_value],
        "Ethnicity": [ethnicity_value],
        "ParentalEducation": [parental_education_value],
        "StudyTimeWeekly": [study_time],
        "Absences": [absences],
        "Tutoring": [tutoring_value],
        "ParentalSupport": [parental_support_value],
        "Extracurricular": [extracurricular_value],
        "Sports": [sports_value],
        "Music": [music_value],
        "Volunteering": [volunteering_value],
        "GradeClass": [grade_class_value]
    })

    prediction = model.predict(input_data)[0]

    # Keep prediction within GPA range
    prediction = max(0, min(4, prediction))

    st.success(f"🎓 Predicted GPA: {prediction:.2f}")

    if prediction >= 3.5:
        st.info("🌟 Excellent predicted academic performance!")
    elif prediction >= 3.0:
        st.info("👍 Good predicted academic performance.")
    elif prediction >= 2.0:
        st.warning("📚 The student may benefit from additional academic support.")
    else:
        st.error("⚠️ The prediction indicates a need for significant academic support.")
