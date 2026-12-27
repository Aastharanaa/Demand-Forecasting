<p align="center">
  <img src="assets/banner.png" alt="Demand Forecasting Dashboard Banner" width="100%">
</p>

<br>

# 📈 Demand Forecasting Dashboard

# 📈 Demand Forecasting Dashboard

An AI-powered retail demand forecasting dashboard built using **Python**, **Streamlit**, **SARIMAX**, and **Random Forest Regression** to forecast weekly sales, compare forecasting models, and generate actionable business insights.

<p align="center">

<img src="https://img.shields.io/badge/Python-3.11-blue?logo=python">
<img src="https://img.shields.io/badge/Streamlit-App-red?logo=streamlit">
<img src="https://img.shields.io/badge/Scikit--Learn-RandomForest-orange?logo=scikitlearn">
<img src="https://img.shields.io/badge/Machine-Learning-green">
<img src="https://img.shields.io/badge/License-MIT-yellow">
<img src="https://img.shields.io/badge/Model-HuggingFace-yellow?logo=huggingface">

</p>
---

## 🎥 Project Demo

Experience the complete interactive dashboard below.

<p align="center">
  <img src="assets/Animation.gif" alt="Demand Forecasting Dashboard Demo" width="100%">
</p>

---


## 🚀 Live Demo

🔗 **Streamlit App**  
https://demand-forecasting-2zcsftds8hydu7eag5kfhd.streamlit.app/

---

## ✨ Key Features

- 📊 Interactive Executive Dashboard
- 🤖 Random Forest & SARIMAX Forecasting
- 📈 Actual vs Predicted Demand Analysis
- 📉 Forecast Error Distribution
- 📊 Business Intelligence & KPI Dashboard
- 📁 Download Forecast Results as CSV
- ☁️ Model hosted externally for efficient deployment

---

## 🛠 Tech Stack

| Category | Technologies |
|----------|--------------|
| Programming | Python |
| Dashboard | Streamlit |
| Machine Learning | Scikit-learn (Random Forest) |
| Time Series | Statsmodels (SARIMAX) |
| Data Processing | Pandas, NumPy |
| Visualization | Plotly, Matplotlib |

---

## 📊 Dashboard Modules

- 🏠 Executive Dashboard
- 📈 Forecast Analysis
- ⚖️ Model Comparison
- 💡 Business Insights
- 📥 Forecast Export

---

### 📊 Actual vs Predicted Demand

Shows the comparison between actual weekly sales and model predictions.

![Actual vs Predicted](assets/actual_vs_predicted.png)

### 📉 Prediction Error Distribution

Visualizes the distribution of prediction errors to evaluate forecasting performance.

![Prediction Error Distribution](assets/prediction_error_distribution.png)

### 🔍 Feature Importance

Highlights the variables contributing most to demand prediction.

![Feature Importance](assets/feature_importance.png)

---

## 📊 Model Evaluation

The dashboard evaluates two forecasting approaches: a traditional time-series model (**SARIMAX**) and a machine learning model (**Random Forest Regression**).

| Metric | SARIMAX | Random Forest |
|:-------|---------:|--------------:|
| **MAE** | **13,705.54** | **2,650.76** ✅ |
| **RMSE** | **14,933.13** | **5,262.35** ✅ |
| **MAPE** | **73.39%** | **10.19%** ✅ |
| **Best Overall Model** | — | 🏆 **Random Forest** |

## 🏆 Results Summary

| Area | Result |
|------|--------|
| Best Model | Random Forest Regression |
| MAE Improvement | ~80% lower error compared to SARIMAX |
| MAPE Improvement | Reduced from 73.39% to 10.19% |
| Deployment | Streamlit Cloud |
| Dashboard | Interactive Business Analytics Platform |

### 📈 Model Insights

- **Random Forest** achieved significantly lower prediction errors than SARIMAX across all evaluation metrics.
- Feature engineering using historical sales (lag features), rolling averages, and external business variables substantially improved forecasting accuracy.
- **SARIMAX** effectively captured seasonal trends and served as a strong statistical baseline for comparison.
- The comparison demonstrates the advantage of machine learning models for complex retail demand forecasting tasks.

### 💼 Business Impact

Improved forecasting accuracy helps businesses:

- 📦 Optimize inventory planning
- 📉 Reduce stock shortages and overstock
- 💰 Minimize inventory holding costs
- 📊 Improve demand visibility
- 🎯 Support data-driven business decisions

---

## 📖 Overview

Accurate demand forecasting is essential for inventory optimization, supply chain planning, and revenue growth.

This dashboard enables users to:

- 📊 Explore historical retail sales
- 📈 Compare forecasting models
- 🤖 Generate demand predictions
- 📉 Evaluate forecasting accuracy
- 💡 Support business decision-making

---

## 🏗️ System Architecture

```mermaid
flowchart TD

A[Retail Sales Dataset] --> B[Data Cleaning & Preprocessing]

B --> C[Feature Engineering]

C --> D1[SARIMAX Forecasting]
C --> D2[Random Forest Regression]

D1 --> E[Forecast Evaluation]
D2 --> E

E --> F[Model Comparison]

F --> G[Interactive Streamlit Dashboard]

G --> H1[Executive Dashboard]
G --> H2[Forecast Analysis]
G --> H3[Business Insights]
G --> H4[Model Performance]
```

The application follows a complete end-to-end machine learning workflow, beginning with retail sales preprocessing and feature engineering, followed by forecasting using SARIMAX and Random Forest models. Both models are evaluated and compared before the results are presented through an interactive Streamlit dashboard.

---

## ☁️ Deployment Optimization

To improve deployment performance:

- 🤗 Model hosted on Hugging Face Hub
- ⚡ Automatic model download during startup
- 🧠 Streamlit resource caching enabled
- 🚀 Reduced startup time by avoiding model retraining

---

## 🤗 Model Repository

The trained forecasting model is hosted on Hugging Face Hub for efficient deployment.

🔗 Model: (https://huggingface.co/Aastharanaa/retail-demand-forecasting-model)

The Streamlit application automatically downloads the trained model during startup, avoiding model retraining and improving deployment speed.

---

## 📊 Dataset Overview
Dataset Statistics:

- 📌 643K+ weekly sales records
- 🏪 45 stores
- 🏷️ 81 departments
- 📅 Historical retail sales data with external factors

| Feature | Description |
|---------|-------------|
| Weekly Sales | Target variable for forecasting |
| Store | Store identifier |
| Department | Product category information |
| Holiday Flags | Holiday impact analysis |
| Temperature | Weather influence |
| Fuel Price | External economic factor |
| CPI | Consumer Price Index |
| Unemployment | Economic indicator |
| Markdown Features | Promotional impact |

The retail dataset contains:

- Weekly Sales
- Store Information
- Department Information
- Holiday Flags
- Temperature
- Fuel Price
- Consumer Price Index (CPI)
- Unemployment Rate
- Markdown Features

---

### Dataset Source

The project uses the Walmart Store Sales Forecasting dataset containing historical weekly sales data along with store information and external economic factors.

Dataset includes:

- Weekly sales history
- Store and department information
- Holiday effects
- Weather conditions
- Economic indicators
- Promotional markdown data

---

## 📁 Project Structure

```text
Demand-Forecasting/
│
├── app.py
├── assets/
├── components/
├── data/
├── pages/
├── src/
├── utils/
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

```bash
git clone https://github.com/Aastharanaa/Demand-Forecasting.git
cd Demand-Forecasting
pip install -r requirements.txt
streamlit run app.py
```

---

## 🎯 Project Goals

- Improve demand prediction accuracy
- Compare forecasting techniques
- Support inventory planning
- Enable data-driven business decisions
- Deliver an interactive analytics dashboard

---

## 🔮 Future Improvements

- LSTM-based Forecasting
- XGBoost Forecasting
- Prophet Integration
- Multi-store Forecasting
- Real-time Data Pipeline
- Power BI Integration
- Automated Report Generation

---

## 👩‍💻 Author

**Aastha Rana**

B.Tech Computer Science Engineering

**Aspiring Data Analyst | Data Scientist | Machine Learning Engineer**

- GitHub: https://github.com/Aastharanaa
- LinkedIn: https://www.linkedin.com/in/aastha-rana-86bb23272/

---

⭐ If you found this project useful, consider giving it a star!
