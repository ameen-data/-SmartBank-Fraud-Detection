# 🏦 SmartBank – Intelligent Banking Fraud Detection System

## 📌 Project Overview

SmartBank is an end-to-end Data Science and Machine Learning project designed to identify potentially fraudulent banking transactions.

The system uses a Random Forest classification model to analyze transaction patterns and predict whether a transaction may be fraudulent. It integrates Python, PostgreSQL, Power BI, and Streamlit to create an interactive fraud detection and analytics solution.

This project uses a synthetic dataset for educational and portfolio purposes.

## 🎯 Business Problem

Financial institutions process large volumes of transactions every day. Detecting suspicious transactions manually can be time-consuming and inefficient.

SmartBank aims to demonstrate how Machine Learning can help identify potentially suspicious financial activities and support fraud analytics.

## 🚀 Project Objectives

- Detect potentially fraudulent banking transactions.
- Analyze transaction behavior and patterns.
- Build a Machine Learning classification model.
- Store transaction data in PostgreSQL.
- Visualize fraud analytics using Power BI.
- Deploy an interactive prediction application using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing and Machine Learning |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Exploratory Data Analysis |
| Scikit-learn | Random Forest classification |
| PostgreSQL | Database management |
| Power BI | Interactive analytics dashboard |
| Streamlit | Web application |
| Joblib | Model serialization |
| GitHub | Version control and project hosting |

## 📂 Project Structure

```text
SmartBank-Fraud-Detection/
│
├── app.py
├── requirements.txt
├── smartbank_fraud_model.pkl
│
├── banking_fraud_dataset.csv
├── banking_fraud_cleaned.csv
├── banking_fraud_feature_engineered.csv
│
├── trained ml model.ipynb
├── predict_fraud_counts.ipynb
│
├── smart bank fraud analytics.pbix
├── project architecture.txt
├── how run application.txt
│
├── Screenshot 2026-12-21 110459.png
├── LICENSE
└── README.md
```

## 🔄 Machine Learning Workflow

1. Data Collection
2. Data Cleaning
3. Exploratory Data Analysis
4. Feature Engineering
5. Feature Preprocessing
6. Train-Test Split
7. Random Forest Model Training
8. Fraud Prediction
9. Model Saving using Joblib
10. Streamlit Deployment

## 🧠 Machine Learning Algorithm

### Random Forest Classifier

Random Forest is an ensemble Machine Learning algorithm that combines multiple decision trees to improve classification performance.

The model predicts:

- `0` — Legitimate Transaction
- `1` — Potential Fraudulent Transaction

### Feature Engineering

The project includes the following engineered features:

| Feature | Description |
|---|---|
| Amount_Ratio | Transaction amount relative to average transaction amount |
| High_Amount | Identifies transactions exceeding ₹10,000 |
| Frequent_Transaction | Identifies more than 10 transactions within 24 hours |
| Account_Category | Categorizes accounts based on account age |

## 📊 Power BI Dashboard

The Power BI dashboard provides analytical insights into:

- Total Transactions
- Fraud Transactions
- Legitimate Transactions
- Fraud Rate
- Fraud Amount
- Fraud by Transaction Type
- International Transaction Analysis

## 🌐 Streamlit Web Application

The deployed application allows users to:

- Enter transaction details.
- Predict potential fraud.
- View model-generated fraud probability.
- View transaction risk levels.
- Analyze transaction information interactively.

### Live Application

[Click here to open SmartBank Fraud Detection](https://ihjczq6hwdh2wwpvs5awjh.streamlit.app/)

Replace `YOUR_STREAMLIT_APP_URL` with your actual Streamlit Cloud URL.

## 💻 Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/ameen-data/-SmartBank-Fraud-Detection.git
```

### 2. Navigate to the Project Folder

```bash
cd -SmartBank-Fraud-Detection
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

## 📈 Project Impact

This project demonstrates the application of Machine Learning in financial fraud analytics through:

- Automated transaction classification.
- Identification of potentially suspicious transaction patterns.
- Interactive data visualization.
- Integration of Machine Learning with database and web technologies.

## ⚠️ Disclaimer

This project is intended for educational and portfolio purposes only.

The dataset is synthetic, and the model is not validated for real-world banking use. Predictions and probability scores should not be interpreted as reliable real-world fraud assessments.

## 👨‍💻 Author

**Ameen**

BCA Student | Data Science | Artificial Intelligence | Machine Learning

GitHub: [ameen-data](https://github.com/ameen-data)

## ⭐ Support

If you find this project useful, consider giving the repository a star!
