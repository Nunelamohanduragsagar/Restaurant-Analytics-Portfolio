import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
import os

# --- 1. SETUP & LOAD DATA ---
print("Loading Sales Data...")
data_path = "../01_Raw_Data/sales_data.csv"
menu_path = "../01_Raw_Data/menu_data.csv"

df_sales = pd.read_csv(data_path)
df_menu = pd.read_csv(menu_path)

# Merge to get Item Names
df = df_sales.merge(df_menu, on="Item_ID")

# --- 2. PREPARE THE DATA (Feature Engineering) ---
# We want to predict sales for the "Star" item: Truffle Burger
target_item = "Truffle Burger"
print(f"Training Forecast Model for: {target_item}...")

# Filter for just that item
item_data = df[df["Item_Name"] == target_item].copy()

# Group by Date to see daily total quantity
daily_sales = item_data.groupby("Date")["Quantity"].sum().reset_index()

# Convert Date to a number (Day 1, Day 2, etc.) so the machine can understand it
daily_sales["Date"] = pd.to_datetime(daily_sales["Date"])
daily_sales["Day_Num"] = (daily_sales["Date"] - daily_sales["Date"].min()).dt.days

# Define X (Input: Day Number) and y (Output: Quantity Sold)
X = daily_sales[["Day_Num"]]
y = daily_sales["Quantity"]

# --- 3. TRAIN THE MODEL (Machine Learning) ---
model = LinearRegression()
model.fit(X, y)
print("Model Trained Successfully!")

# --- 4. PREDICT THE FUTURE (Next 7 Days) ---
last_day = daily_sales["Day_Num"].max()
future_days = np.array([[last_day + i] for i in range(1, 8)]) # Next 7 days
predictions = model.predict(future_days)

print("\n--- FORECAST FOR NEXT WEEK ---")
for i, pred in enumerate(predictions, 1):
    print(f"Day {i}: {int(pred)} burgers")

# --- 5. VISUALIZE THE RESULT ---
plt.figure(figsize=(10, 6))
plt.scatter(daily_sales["Date"], daily_sales["Quantity"], color='blue', label='Actual Sales')
plt.plot(daily_sales["Date"], model.predict(X), color='green', linestyle='--', label='Trend Line')

# Plot the forecast points (we need dates for them)
future_dates = [daily_sales["Date"].max() + pd.Timedelta(days=i) for i in range(1, 8)]
plt.scatter(future_dates, predictions, color='red', s=100, label='Forecast (Next 7 Days)')

plt.title(f"Sales Forecast: {target_item}")
plt.xlabel("Date")
plt.ylabel("Units Sold")
plt.legend()
plt.grid(True)

# Save the chart
output_chart = "../03_Dashboards/forecast_chart.png"
plt.savefig(output_chart)
print(f"\nChart saved to: {output_chart}")
print("Opening chart now...")
plt.show()