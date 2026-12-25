# 💧 Water Potability Prediction

**An End-to-End Machine Learning Project with an Interactive Web Application**

🌐 **Live Demo:** https://water-potability-prediction-b2nrdhwdvjiysfesb28jcu.streamlit.app/

💻 **GitHub Repository:** https://github.com/mohithdon/Water-Potability-Prediction

---

## 📌 Project Overview

Water quality is an important factor in protecting public health. This project uses Machine Learning algorithms to predict whether water is potentially suitable for drinking based on its physicochemical properties.

The project includes data preprocessing, model training, model evaluation, algorithm comparison, and an interactive Streamlit web application that allows users to enter water-quality parameters and receive predictions.

**Important:** This application provides an ML-based prediction for educational purposes. It is not a certified water-quality testing system.

## 🎯 Objectives

- Analyze water-quality parameters using Python.
- Perform data preprocessing and handle missing values.
- Train multiple Machine Learning classification algorithms.
- Compare model performance using evaluation metrics.
- Select a suitable model for prediction.
- Build and deploy an interactive web application.

## 📊 Dataset Information

The project uses `water_potability.csv`.

- Total records: 3,276
- Input features: 9
- Target variable: Potability
- Problem type: Binary Classification

### Input Features

| Feature | Description |
|---|---|
| pH | Acidity or alkalinity of water |
| Hardness | Mineral hardness |
| Solids | Total dissolved solids |
| Chloramines | Chloramine concentration |
| Sulfate | Sulfate concentration |
| Conductivity | Electrical conductivity |
| Organic Carbon | Organic carbon concentration |
| Trihalomethanes | Trihalomethane concentration |
| Turbidity | Water cloudiness |

**Target Variable:**
- 0 – Not Potable
- 1 – Potable

## 🧠 Machine Learning Algorithms

Three classification algorithms were implemented and compared:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier

### Data Preprocessing

- Missing values handled using median imputation.
- Stratified train-test split (80:20).
- Stratified 5-fold cross-validation.
- Model evaluation using accuracy and F1-score.

## 📈 Model Performance

The following are the recorded test-set results from the project:

| Algorithm | Accuracy | F1-Score |
|---|---:|---:|
| Logistic Regression | 52.4% | 46.6% |
| Decision Tree | 63.9% | 33.2% |
| Random Forest | 64.2% | 49.7% |

**Selected Model:** Random Forest Classifier.

It achieved the highest recorded cross-validation F1-score of approximately 0.541 among the evaluated models.

## 🌐 Web Application Features

The project is deployed using Streamlit Community Cloud.

The application contains four sections:

- 🏠 **Home Dashboard:** Project overview and key information.
- 🔬 **Water Prediction:** Enter nine water-quality parameters and receive a prediction.
- 📊 **Model Performance:** Compare the implemented algorithms.
- ℹ️ **About Project:** Learn about the dataset, methodology and technologies.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Jupyter Notebook
- Streamlit
- Git and GitHub

## ⚙️ Project Workflow

1. Dataset collection and exploration.
2. Data cleaning and preprocessing.
3. Missing-value handling.
4. Train-test splitting.
5. Machine Learning model training.
6. Model evaluation and comparison.
7. Random Forest model selection.
8. Model serialization using Joblib.
9. Streamlit application development.
10. Deployment using Streamlit Community Cloud.

## 📂 Project Structure

```text
Water-Potability-Prediction/
│
├── app.py
├── Water_Potability_Prediction.ipynb
├── water_potability.csv
│
├── decision_tree.joblib
├── logistic_regression.joblib
├── random_forest.joblib
│
├── requirements.txt
└── README.md
```

## 🚀 Run the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/mohithdon/Water-Potability-Prediction.git
```

### 2. Navigate to the project folder

```bash
cd Water-Potability-Prediction
```

### 3. Install dependencies

```bash
py -m pip install -r requirements.txt
```

### 4. Run the Streamlit application

```bash
py -m streamlit run app.py
```

The application will open in your browser.

### 5. Run the Jupyter Notebook (optional)

```bash
py -m notebook
```

Open `Water_Potability_Prediction.ipynb` to explore the data
