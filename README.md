# 🧪 Hepatitis C diagnosis using machine learning

This repository contains my Master's Thesis (TFM) in **Biostatistics and Bioinformatics**, focused on building and comparing machine learning models to predict Hepatitis C based on clinical and biochemical data.
The project is designed to be **fully reproducible** and to serve as a professional portfolio example.

## 🎯 Objective

Develop and evaluate supervised machine learning models for **Hepatitis C diagnosis**, including:

- Data ingestion and cleaning.
- Exploratory data analysis (EDA).
- Hypothesis testing and correlation analysis.
- Feature engineering and selection.
- Model training, tuning, and evaluation.
- Performance comparison across multiple algorithms.
- Visual and statistical interpretation of results.


## 📁 Project structure

```bash
hepatitis-c-diagnosis/
│
├── data/
│   └── hepatitisC.csv      # Original dataset (hepatitisC.csv)
│
├── script/
│   └── main_hcv.py         # CLI to export figures/tables
│
├── out_hcv/ 
│
├── README.md
├── requirements.txt         # Dependencies
└── LICENSE

## 🛠️ Tools and libraries

- Python ≥ 3.10
- Data handling: pandas, numpy
- Statistical analysis: statsmodels, scipy
- Visualization: matplotlib, seaborn
- Machine learning: scikit-learn, imbalanced-learn
- Model persistence: joblib


## 🧪 Analysis overview

- Data cleaning and preprocessing
- Variable distributions and exploratory plots
- Hypothesis testing (t-test, chi²)
- Correlation analysis (Pearson, Spearman)
- Machine learning models: logistic regression, random forest, SVM, KNN, XGBoost
- Performance comparison: accuracy, recall, F1-score, ROC-AUC
- Result interpretation and visual summary

## 📊 Dataset

The dataset `hepatitisC.csv` includes:
- Patient age and sex
- Biochemical markers: ALB, ALP, ALT, AST, BIL, CHE, CHOL, CREA, GGT, PROT.
- Diagnostic category for hepatitis C

## 🚀 How to run the project

### 1. Create and activate a virtual environment
### 2. Install dependencies

```bash 
pip install -r requirements.txt

### 3. Run the main pipeline

```bash 
python scripts/main_hcv.py --csv data/hepatitisC.csv --outdir outputs


## 👩‍⚕️ Author

**Elena Álvarez**
Master's in Biostatistics and Bioinformatics – CEMP
[LinkedIn](https://www.linkedin.com/in/elenaalvg)

## 📄 License
This project is licensed under the MIT License – see the LICENSE file for details.
