# Student Performance Prediction 📚🤖

A Machine Learning project that predicts student GPA using **Linear Regression** based on academic and personal factors.

## 📌 Project Overview

This project builds a predictive model to estimate students' GPA using different academic, personal, and lifestyle-related factors.

The project follows a complete Machine Learning workflow, including:

* Data loading and exploration
* Data preprocessing
* Feature selection
* Train-test splitting
* Model training
* Prediction
* Model evaluation
* Data visualization

The goal is to demonstrate how Machine Learning can be applied to analyze and predict student academic performance.

---

## 🎯 Objective

The objective of this project is to develop a regression model that can predict student GPA and identify patterns that influence academic performance.

---

## 🛠️ Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Matplotlib
* Google Colab
* Jupyter Notebook

---

## 📂 Dataset

The dataset contains information about students, including academic and personal factors.

### Features Used:

* Age
* Gender
* Ethnicity
* Parental Education
* Weekly Study Time
* Absences
* Tutoring
* Parental Support
* Extracurricular Activities
* Sports
* Music
* Volunteering
* Grade Class

### Target Variable:

* **GPA**

---

## 🧠 Machine Learning Model

### Linear Regression

Linear Regression was used because the target variable (**GPA**) is a continuous numerical value.

The model learns the relationship between student-related factors and GPA to make predictions.

---

## 🔄 Machine Learning Workflow

1. Import required libraries
2. Load the dataset
3. Explore and analyze the data
4. Select input features and target variable
5. Split data into training and testing sets
6. Train the Linear Regression model
7. Generate predictions
8. Evaluate model performance
9. Visualize actual vs predicted values

---

## 📊 Model Evaluation

The model performance was evaluated using:

* Mean Absolute Error (MAE)
* Mean Squared Error (MSE)
* Root Mean Squared Error (RMSE)
* R² Score

### Results

```
R² Score: 0.957
```

The model achieved an R² score of **0.957**, meaning it explains approximately **95.7% of the variation in student GPA**, showing strong predictive performance.

---

## 📈 Visualization

The project includes an **Actual GPA vs Predicted GPA** scatter plot to visualize how closely the model predictions match the real GPA values.

Example:

```
Actual GPA  vs  Predicted GPA
```

---

## 🔮 Prediction Example

The trained model can predict GPA for new students by providing their academic and personal information.

Example input:

* Age
* Study time
* Absences
* Parental support
* Extracurricular activities

Output:

```
Predicted GPA: X.XX
```

---

## 📁 Project Structure

```
Student-Performance-Prediction/
│
├── README.md
├── LICENSE
├── .gitignore
├── Student_Performance_Prediction.ipynb
└── Student_performance_data _ 2.csv
```

---

## ▶️ How to Run This Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_LINK
```

### 2. Install required libraries

```bash
pip install pandas numpy scikit-learn matplotlib jupyter
```

### 3. Open the notebook

Run:

```
Student_Performance_Prediction.ipynb
```

You can open it using:

* Google Colab
* Jupyter Notebook

---

## 🚀 Future Improvements

Possible improvements:

* Try advanced regression algorithms
* Compare multiple ML models
* Add feature importance analysis
* Create a Streamlit web application
* Deploy the prediction system online

---

## 👨‍💻 Author

**Aryan**

Machine Learning Enthusiast | Python Developer

---

⭐ If you found this project useful, consider giving it a star!

