import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

# Set up parameters
num_transactions = 2000
categories = ['Groceries', 'Rent', 'Dining', 'Subscriptions', 'Utilities', 'Travel']
start_date = datetime(2025, 1, 1)

# Generate random data
data = {
    'Date': [start_date + timedelta(days=random.randint(0, 365)) for _ in range(num_transactions)],
    'Category': [random.choice(categories) for _ in range(num_transactions)],
    # Generate realistic amounts (Rent is high, Subscriptions are low)
    'Amount': [
        round(random.uniform(1000, 2000), 2) if cat == 'Rent'
        else round(random.uniform(5, 30), 2) if cat == 'Subscriptions'
        else round(random.uniform(10, 150), 2) 
        for cat in random.choices(categories, k=num_transactions)
    ]
}

# Save to CSV
df = pd.DataFrame(data)
df = df.sort_values(by='Date')
df.to_csv('mock_transactions.csv', index=False)
print("✅ mock_transactions.csv generated successfully!")
