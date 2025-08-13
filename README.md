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
│   ├── dataset              # Original dataset (hepatitisC.csv)
│   └── processed/          # Final datasets for modeling (ignored by git)
│
├── notebooks/
│   ├── 01_EDA.ipynb         # Exploratory data analysis
│   ├── 02_Statistics.ipynb  # Hypothesis tests and correlations
│   ├── 03_Modeling.ipynb    # Model training and evaluation
│   └── 04_Report.ipynb      # Figures and tables for the final report
│
├── src/
│   ├── __init__.py
│   ├── data.py              # Data loading and preprocessing functions
│   ├── preprocess.py        # Cleaning, scaling, encoding
│   ├── features.py          # Feature engineering and selection
│   ├── models.py            # Model definitions
│   ├── train.py             # Training and tuning
│   ├── evaluate.py          # Evaluation and metrics
│   └── utils.py             # Helpers and constants
│
├── scripts/
│   ├── run_eda.py           # CLI to execute EDA pipeline
│   ├── run_modeling.py      # CLI to execute modeling pipeline
│   └── generate_report.py   # CLI to export figures/tables
│
├── results/
│   ├── figures/             # Plots, ROC curves, confusion matrices
│   └── tables/              # Performance tables
│
├── configs/                 # YAML configs for experiments
│
├── README.md
├── RUN.md                   # Step-by-step instructions
├── requirements.txt         # Dependencies
├── .gitignore               # Files/folders ignored by git
├── .pre-commit-config.yaml  # Pre-commit hooks configuration
└── LICENSE

## 🛠️ Tools and libraries

- Python ≥ 3.10
- Data handling: pandas, numpy, scipy
- Statistical analysis: statsmodels
- Visualization: matplotlib, seaborn, plotly
- Machine learning: scikit-learn, xgboost, imbalanced-learn
- Reporting: jupyter, Power BI
- Code quality: black, ruff, isort, pre-commit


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

Please refer to the [RUN.md](./RUN.md) file for detailed instructions on setting up the environment and running the notebooks step by step.

## 👩‍⚕️ Author

**Elena Álvarez**
Master's in Biostatistics and Bioinformatics – CEMP
[LinkedIn](https://www.linkedin.com/in/elenaalvg)

## 📄 License
This project is licensed under the MIT License – see the LICENSE file for details.
