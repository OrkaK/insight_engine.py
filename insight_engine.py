import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages

# 1. Ingest Data
print("Loading financial data...")
df = pd.read_csv('mock_transactions.csv')
df['Date'] = pd.to_datetime(df['Date'])
df['Month'] = df['Date'].dt.to_period('M')

# 2. Analyze: Total Spending by Category
category_spend = df.groupby('Category')['Amount'].sum().sort_values(ascending=False)
print("\n--- Total Spending by Category ---")
print(category_spend)

# 3. Analyze: Month-Over-Month Variance (The BA Magic)
# Let's look specifically at 'Dining' trends
dining_df = df[df['Category'] == 'Dining']
monthly_dining = dining_df.groupby('Month')['Amount'].sum()

# Calculate the 3-month moving average
monthly_dining_ma = monthly_dining.rolling(window=3).mean()

print("\n--- Dining Anomaly Detection ---")
for month, amount in monthly_dining.items():
    ma = monthly_dining_ma.get(month)
    if pd.notna(ma) and amount > (ma * 1.25): # Flag if 25% higher than moving average
        print(f"⚠️ FLAG: High Dining spend in {month}: ${amount:.2f} (Avg: ${ma:.2f})")

# 4. Predict: Next Month's Grocery Bill
grocery_df = df[df['Category'] == 'Groceries']
monthly_grocery = grocery_df.groupby('Month')['Amount'].sum()

# Simple linear regression for prediction
x = np.arange(len(monthly_grocery))
y = monthly_grocery.values
slope, intercept = np.polyfit(x, y, 1)

next_month_idx = len(monthly_grocery)
next_month_prediction = slope * next_month_idx + intercept
next_month = monthly_grocery.index[-1] + 1

print("\n--- Grocery Spend Prediction ---")
print(f"📈 Predicted Grocery spend for {next_month}: ${next_month_prediction:.2f}")

# 5. Export to PDF Report
pdf_filename = 'financial_insight_report.pdf'
with PdfPages(pdf_filename) as pdf:
    # --- Page 1: Dining Anomalies ---
    fig1 = plt.figure(figsize=(10, 5))
    monthly_dining.plot(label='Actual Spend', marker='o')
    monthly_dining_ma.plot(label='3-Month Moving Avg', linestyle='--', color='red')

    plt.title("Monthly Dining Spend vs. Trendline")
    plt.xlabel("Month")
    plt.ylabel("Total Spent ($)")
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    pdf.savefig(fig1)
    plt.close(fig1)

    # --- Page 2: Grocery Prediction ---
    fig2 = plt.figure(figsize=(10, 5))
    # Convert period index to strings for proper plotting alignment with new point
    months_str = monthly_grocery.index.astype(str).tolist()
    
    plt.plot(months_str, monthly_grocery.values, label='Actual Spend', marker='o')
    
    # Trendline over existing data
    trendline_y = slope * x + intercept
    plt.plot(months_str, trendline_y, linestyle='--', color='green', label='Trendline')
    
    # Prediction point
    plt.scatter([str(next_month)], [next_month_prediction], color='purple', s=100, label='Next Month Prediction', zorder=5)
    
    plt.title("Grocery Spend Trend & Prediction")
    plt.xlabel("Month")
    plt.ylabel("Total Spent ($)")
    plt.xticks(rotation=45)
    plt.legend()
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    pdf.savefig(fig2)
    plt.close(fig2)

print(f"\n✅ Professional PDF report generated: {pdf_filename}")
