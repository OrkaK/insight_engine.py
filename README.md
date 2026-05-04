# Financial Insight Engine

## The Problem
Users struggle to identify "lifestyle creep" in discretionary categories like dining and subscriptions, and predicting essential costs like groceries.

## The Solution
The Insight Engine calculates a rolling 3-month average for all variable expenses, and uses linear regression to forecast future spending.

## The Outcome
- Automatically flags any month where dining spending jumps 25% above the baseline.
- Predicts next month's grocery bill based on historical trends.
- Outputs a clean, multi-page PDF report (`financial_insight_report.pdf`) with visual insights.

## How to Run
1. Generate the mock data:
   ```bash
   python3 generate_data.py
   ```
2. Run the insight engine:
   ```bash
   python3 insight_engine.py
   ```
