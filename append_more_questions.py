import json
import os
import pandas as pd

notebook_path = 'Food_Delivery_Analysis.ipynb'

# Additional Q&A Code snippets to append
qa_code_blocks = [
    {
        "markdown": "## 5️⃣ More Analysis Questions\nHere are the additional questions requested.",
        "code": None
    },
    {
        "markdown": "### Q11: How many total orders were placed by users with Gold membership?",
        "code": """gold_orders_count = len(final_df[final_df['membership'] == 'Gold'])
print(f"Total orders by Gold members: {gold_orders_count}")"""
    },
    {
        "markdown": "### Q12: What is the total revenue (rounded to nearest integer) generated from orders placed in Hyderabad city?",
        "code": """hyd_revenue = final_df[final_df['city'] == 'Hyderabad']['total_amount'].sum()
print(f"Total revenue from Hyderabad: {round(hyd_revenue)}")"""
    },
    {
        "markdown": "### Q13: How many distinct users placed at least one order?",
        "code": """distinct_users = final_df['user_id'].nunique()
print(f"Number of distinct users: {distinct_users}")"""
    },
    {
        "markdown": "### Q14: What is the average order value (rounded to 2 decimals) for Gold members?",
        "code": """gold_aov = final_df[final_df['membership'] == 'Gold']['total_amount'].mean()
print(f"Average Order Value for Gold members: {gold_aov:.2f}")"""
    },
    {
        "markdown": "### Q15: How many orders were placed for restaurants with rating >= 4.5?",
        "code": """high_rated_orders = len(final_df[final_df['rating'] >= 4.5])
print(f"Orders for restaurants with rating >= 4.5: {high_rated_orders}")"""
    },
    {
        "markdown": "### Q16: How many orders were placed in the top revenue city among Gold members only?",
        "code": """# 1. Identify valid Gold member rows
gold_df = final_df[final_df['membership'] == 'Gold']

# 2. Find the city with the highest revenue among these Gold members
top_gold_city = gold_df.groupby('city')['total_amount'].sum().idxmax()
print(f"Top revenue city for Gold members: {top_gold_city}")

# 3. Count the number of orders in that specific city for Gold members
count_top_city_gold = len(gold_df[gold_df['city'] == top_gold_city])
print(f"Number of orders in {top_gold_city} by Gold members: {count_top_city_gold}")"""
    }
]

# Load existing notebook
try:
    with open(notebook_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)

    # Append new cells
    for block in qa_code_blocks:
        # Append Markdown cell
        nb['cells'].append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [block['markdown']]
        })
        
        # Append Code cell if exists
        if block['code']:
            nb['cells'].append({
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": block['code'].splitlines(keepends=True)
            })

    # Save updated notebook
    with open(notebook_path, 'w', encoding='utf-8') as f:
        json.dump(nb, f, indent=4)

    print("Notebook updated successfully with additional Q&A cells.")

except Exception as e:
    print(f"Error updating notebook: {e}")
