# 🏠 House Price Prediction using Machine Learning

## 📌 Project Overview

This project predicts house prices using Machine Learning techniques. It includes complete data preprocessing, exploratory data analysis (EDA), feature engineering, model training, evaluation, and deployment using Streamlit.

---

## 🚀 Features

- Data Cleaning
- Missing Value Handling
- Exploratory Data Analysis (EDA)
- Feature Selection
- Linear Regression Model
- Random Forest Regression Model
- Model Evaluation
- Model Saving with Joblib
- Interactive Streamlit Web Application

---

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Streamlit
- Joblib

---

## 📂 Project Structure

```
house_price_prediction/
│
├── data/
│   └── train.csv
│
├── models/
│   ├── house_price_model.pkl
│   ├── feature_names.pkl
│   └── scaler.pkl
│
├── notebooks/
│   └── House_Price_Prediction.ipynb
│
├── src/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/house-price-prediction.git
```

Move into the project

```bash
cd house-price-prediction
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## 📊 Machine Learning Model

Random Forest Regressor

### Selected Features

- OverallQual
- GrLivArea
- GarageCars
- GarageArea
- TotalBsmtSF
- 1stFlrSF
- FullBath
- TotRmsAbvGrd
- YearBuilt
- YearRemodAdd

---

## 📈 Model Evaluation

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- R² Score

---

## 👨‍💻 Author

**Srinadhu Krishna Prabath**

- GitHub: https://github.com/krishnaprabath
- LinkedIn: https://www.linkedin.com/in/srinadhukrishnaprabath

---

## ⭐ Future Improvements

- Hyperparameter Tuning
- XGBoost Model
- LightGBM Model
- House Image Support
- Deployment on Streamlit Community Cloud

---