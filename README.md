# 📈 Demand Forecasting Dashboard

An end-to-end Machine Learning powered demand forecasting application built using Python, Streamlit, and Random Forest Regression.

## 🚀 Live Demo

🔗 Streamlit App:
https://demand-forecasting-2zcsftds8hydu7eag5kfhd.streamlit.app/

## 📸 Dashboard Preview

### 🏠 Executive Dashboard

![Executive Dashboard](assets/executive_dashboard.png)

### 📈 Demand Forecasting Dashboard

# 📊 Model Performance

### 📈 Actual vs Predicted Demand

Shows the comparison between actual weekly sales and the model's predicted demand.

![Actual vs Predicted](assets/actual_vs_predicted.png)

---

### 📉 Error Distribution

Distribution of forecasting errors to evaluate prediction quality.

![Prediction Error Distribution](assets/prediction_error_distribution.png)

---

### 🔍 Feature Importance

The Random Forest model identifies the most influential variables affecting demand prediction. Historical sales (lag features) contribute the most, followed by rolling averages and external factors such as temperature and fuel price.

![Feature Importance](assets/feature_importance.png)

![Forecast Analysis](assets/forecast_analysis.png)

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red?logo=streamlit)
![Machine Learning](https://img.shields.io/badge/Machine-Learning-green)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-RandomForest-orange?logo=scikitlearn)

---

## 🚀 Overview

Accurate demand forecasting is critical for inventory optimization, supply chain planning, and revenue growth.

This project provides an interactive analytics dashboard where users can:

- 📊 Explore historical sales
- 📈 Compare forecasting models
- 🤖 Generate future sales predictions
- 📉 Evaluate forecasting accuracy
- 💡 Gain actionable business insights

The dashboard is designed to simulate a real-world retail demand forecasting solution.

---

# ✨ Features

### 📊 Interactive Dashboard

- Executive KPI Cards
- Sales Overview
- Historical Trends
- Forecast Visualization
- Store-wise Analysis
- Department-wise Analysis

---

### 🤖 Forecasting Models

- SARIMAX Time Series Forecasting
- Random Forest Regression
- Forecast Comparison
- Model Performance Evaluation

---

### 📈 Business Analytics

- Weekly Sales Trends
- Seasonal Pattern Analysis
- Holiday Impact
- Fuel Price Analysis
- CPI & Unemployment Analysis
- Markdown Effectiveness

---

### 📉 Performance Metrics

- Actual vs Forecast
- Forecast Error
- Absolute Error
- Percentage Error
- Best Performing Model Selection

---

# 🧠 Machine Learning Workflow

```
Raw Retail Data
        │
        ▼
Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
Train-Test Split
        │
        ├───────────────┐
        ▼               ▼
   SARIMAX        Random Forest
        │               │
        └──────┬────────┘
               ▼
     Forecast Comparison
               ▼
 Interactive Dashboard
```

---

# 🛠 Tech Stack

### Programming

- Python

### Data Processing

- Pandas
- NumPy

### Machine Learning

- Scikit-learn
- Random Forest Regressor

### Time Series

- Statsmodels (SARIMAX)

### Visualization

- Plotly
- Matplotlib

### Dashboard

- Streamlit

---

# 📂 Project Structure

```
Demand Forecast/
│
├── app.py
├── assets/
├── components/
├── data/
├── images/
├── models/
├── notebooks/
├── pages/
├── reports/
├── src/
├── utils/
├── requirements.txt
└── README.md
```

# 📂 Dataset

The project uses retail sales data containing:

- Weekly Sales
- Store Information
- Department Information
- Holiday Flags
- Temperature
- Fuel Price
- Consumer Price Index (CPI)
- Unemployment Rate
- Promotional Markdown Features


---

# 📊 Dashboard Modules

- Executive Dashboard
- Demand Forecasting
- Sales Analysis
- Forecast Comparison
- KPI Monitoring
- Model Evaluation

---

# 📌 Key Forecasting Features

✔ Time Series Forecasting

✔ Machine Learning Forecasting

✔ Interactive Visualizations

✔ Business KPI Dashboard

✔ Historical Sales Analysis

✔ Model Performance Comparison

✔ CSV Export Support

---

# 📈 Forecast Evaluation

The dashboard evaluates multiple forecasting models using:

- Mean Absolute Error (MAE)
- Forecast Error
- Absolute Error
- Percentage Error
- Best Model Selection

---

# 📸 Dashboard Preview


# ⚙ Installation

Clone the repository

```bash
git clone https://github.com/Aastharanaa/Demand-Forecasting.git
```

Move into the project

```bash
cd Demand-Forecasting
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the dashboard

```bash
streamlit run app.py
```

---

# 🎯 Project Goals

- Improve demand prediction accuracy
- Compare forecasting techniques
- Support inventory planning
- Enable business decision making
- Provide an interactive analytics experience

---

# 🔮 Future Improvements

- Deep Learning (LSTM)
- XGBoost Forecasting
- Prophet Integration
- Multi-store Forecasting
- Real-time Data Pipeline
- Power BI Integration
- Automated Report Generation

---

# 👩‍💻 Author

**Aastha Rana**

B.Tech Computer Science Engineering

Data Analyst | Data Science | Machine Learning

GitHub: [Aastharanaa](https://github.com/Aastharanaa)

LinkedIn: [Aastha Rana](https://www.linkedin.com/in/aastha-rana-86bb23272/)
---

## ⭐ If you found this project useful, consider giving it a star!