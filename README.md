# 🍔 Restaurant Profitability & Demand Forecasting

## 📌 Project Overview
An end-to-end analytics project to optimize menu pricing and inventory for a restaurant chain.
The goal was to identify "Star" products vs. "Money Losers" and predict future demand to reduce waste.

## 🛠️ Tech Stack
* **Python:** Data generation (Pandas) & Sales Forecasting (Scikit-Learn).
* **SQL:** Data aggregation and Profit Margin calculation.
* **Power BI:** Interactive BCG Matrix Dashboard.

## 📊 Key Insights
* **Truffle Burger** is the primary revenue driver (High Profit/High Vol).
* **Lobster Mac** was identified as a "Dog" (Low Profit/Low Vol) -> Recommended removal.
* **Forecast:** The ML model predicts a steady demand of ~10 units/day for the Truffle Burger next week.

## 📂 Structure
* `01_Raw_Data/`: Generated transaction datasets.
* `02_Scripts/`: Python scripts for data generation & ML forecasting.
* `03_Dashboards/`: PDF exports of the Power BI analysis.

## 🚀 How to Run
1.  Run `generate_data.py` to create fresh data.
2.  Run `forecast_sales.py` to see the machine learning predictions.