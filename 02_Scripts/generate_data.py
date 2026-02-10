import pandas as pd
import numpy as np
import random
import os
from datetime import datetime, timedelta

# --- SETUP: Ensure Data Folder Exists ---
# This ensures the script works no matter where you run it from
output_folder = "../01_Raw_Data"  # Relative path to the data folder
os.makedirs(output_folder, exist_ok=True)

# --- CONFIGURATION ---
NUM_DAYS = 90  # 3 months of data
NUM_ITEMS = 15
AVG_DAILY_TRANSACTIONS = 60

# --- 1. GENERATE MENU ITEMS (The Product List) ---
print("Generating Menu Data...")
menu_items = [
    (101, "Truffle Burger", "Main", 18.00, 6.00),    # High Margin, High Price
    (102, "Cheese Pizza", "Main", 12.00, 3.50),      # Standard Item
    (103, "Soda", "Drink", 3.00, 0.20),              # High Margin (Star)
    (104, "Lobster Mac", "Main", 28.00, 20.00),      # Low Margin (Dog)
    (105, "Caesar Salad", "Side", 9.00, 3.00),
    (106, "Fries", "Side", 5.00, 1.00),
    (107, "Steak", "Main", 35.00, 18.00),
    (108, "Ice Cream", "Dessert", 6.00, 2.00),
    (109, "Wine Glass", "Drink", 10.00, 3.00),
    (110, "Soup", "Side", 7.00, 2.00)
]

df_menu = pd.DataFrame(menu_items, columns=["Item_ID", "Item_Name", "Category", "Price", "Cost"])

# --- 2. GENERATE SALES DATA (The Transactions) ---
print("Generating Sales Data...")
sales_data = []
start_date = datetime.today() - timedelta(days=NUM_DAYS)

for day in range(NUM_DAYS):
    current_date = start_date + timedelta(days=day)
    date_str = current_date.strftime("%Y-%m-%d")
    
    # Simulate weekend spikes (Friday-Sunday are busier)
    daily_volume = AVG_DAILY_TRANSACTIONS
    if current_date.weekday() >= 4: 
        daily_volume = int(daily_volume * 1.4)

    for _ in range(daily_volume):
        # Weighted random choice: Burgers and Fries sell more than Lobster
        item = random.choices(menu_items, weights=[10, 8, 15, 2, 6, 12, 3, 5, 8, 4], k=1)[0]
        
        sales_data.append({
            "Date": date_str,
            "Transaction_ID": random.randint(10000, 99999),
            "Item_ID": item[0],
            "Quantity": np.random.choice([1, 1, 1, 2, 3], p=[0.6, 0.2, 0.1, 0.05, 0.05]), # Most people buy 1
            "Customer_Rating": np.random.choice([1, 2, 3, 4, 5], p=[0.05, 0.05, 0.1, 0.3, 0.5]) # Mostly good ratings
        })

df_sales = pd.DataFrame(sales_data)

# --- 3. SAVE TO CSV ---
menu_path = os.path.join(output_folder, "menu_data.csv")
sales_path = os.path.join(output_folder, "sales_data.csv")

df_menu.to_csv(menu_path, index=False)
df_sales.to_csv(sales_path, index=False)

print(f"\nSUCCESS! Data generated in '{output_folder}'")
print(f"1. {menu_path}")
print(f"2. {sales_path}")