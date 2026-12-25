# 💧 Water Potability Prediction using Machine Learning

A Machine Learning project that analyzes water quality measurements and predicts whether a water sample is potable or non-potable using three classification algorithms.

## 📌 Project Overview

Water quality is an important factor in public health. This project uses machine learning techniques to analyze water quality parameters and predict potability.

The project compares three classification algorithms:

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

The models are evaluated using accuracy, precision, recall, F1-score, and cross-validation.

## 🎯 Objectives

- Analyze water quality data.
- Handle missing values and prepare the dataset.
- Train multiple machine learning classification models.
- Compare model performance.
- Select a model using cross-validation F1-score.

## 📊 Dataset Information

- Total records: 3,276
- Input features: 9
- Target variable: Potability
- Target classes:
  - `0` – Non-potable
  - `1` – Potable

### Input Features

| Feature | Description |
|---|---|
| pH | Acidity or alkalinity |
| Hardness | Water hardness |
| Solids | Total dissolved solids |
| Chloramines | Chloramine concentration |
| Sulfate | Sulfate concentration |
| Conductivity | Electrical conductivity |
| Organic_carbon | Organic carbon level |
| Trihalomethanes | Trihalomethane concentration |
| Turbidity | Water cloudiness |

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib
- Jupyter Notebook

## ⚙️ Data Preprocessing

- Checked missing values and duplicate records.
- Removed duplicate records.
- Applied median imputation using Scikit-learn pipelines.
- Applied feature scaling for Logistic Regression.
- Used stratified train-test splitting (80:20).
- Used balanced class weights to address class imbalance.

## 🤖 Machine Learning Models

1. Logistic Regression
2. Decision Tree
3. Random Forest

## 📈 Model Performance

| Algorithm | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Logistic Regression | 52.4% | 41.5% | 53.1% | 46.6% |
| Decision Tree | 63.9% | 59.6% | 23.0% | 33.2% |
| Random Forest | 64.2% | 55.0% | 45.3% | 49.7% |

**Selected Model: Random Forest**

Random Forest achieved the highest 5-fold cross-validation F1-score of 0.541 on the training data.

## 📁 Project Structure

```text
Water-Potability-Prediction/
│
├── Water_Potability_Prediction.ipynb
├── water_potability.csv
├── decision_tree.joblib
├── logistic_regression.joblib
├── random_forest.joblib
├── requirements.txt
└── README.md
```

## 🚀 Installation and Execution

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
pip install -r requirements.txt
```

### 4. Launch Jupyter Notebook

```bash
jupyter notebook
```

### 5. Open and run

Open `Water_Potability_Prediction.ipynb` and execute the notebook cells.

Keep the CSV file in the same directory as the notebook.

## 📌 Model Files

The trained classification pipelines are saved using Joblib:

- `decision_tree.joblib`
- `logistic_regression.joblib`
- `random_forest.joblib`

## ⚠️ Limitations

- Model performance is modest.
- The dataset source and sampling methodology are not documented in the project.
- The dataset does not include all possible water contaminants, such as bacteria and heavy metals.
- Feature importance does not establish causation.

**Important:** This project is for educational purposes only. A model prediction is not proof that water is safe for drinking. Always use accredited laboratory testing to determine water safety.

## 👨‍💻 Author

**Mohith Jhajhrya**

GitHub: https://github.com/mohithdon

---

⭐ If you find this project interesting, consider giving the repository a star!
