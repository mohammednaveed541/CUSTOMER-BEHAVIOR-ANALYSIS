# -------------------------------------------
# CUSTOMER BEHAVIOR ANALYSIS – PROJECT 1
# -------------------------------------------

# 📌 Step 1: Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Styling
plt.style.use("classic")

# 📌 Step 2: Load Dataset
df = pd.read_csv("customer_behavior.csv")
df.head()

# 📌 Step 3: Dataset Overview
print(df.info())
print(df.describe())
df.isnull().sum()

# 📌 Step 4: Data Cleaning
df.drop_duplicates(inplace=True)
df['Purchase Date'] = pd.to_datetime(df['Purchase Date'])

# Fill missing values
df['Product Category'].fillna("Unknown", inplace=True)
df['Amount Spent'].fillna(df['Amount Spent'].median(), inplace=True)

# 📌 Step 5: Add new columns
df['Year'] = df['Purchase Date'].dt.year
df['Month'] = df['Purchase Date'].dt.month
df['Day'] = df['Purchase Date'].dt.day
df['Purchase Count'] = 1

# 📌 Step 6: Customer Segmentation by Frequency
customer_freq = df.groupby("Customer ID")['Purchase Count'].sum().reset_index()

# Rule:
# Frequent = >10 purchases
# Occasional = 5-10
# One-time = <5

def segment(x):
    if x > 10:
        return "Frequent Buyer"
    elif x >= 5:
        return "Occasional Buyer"
    else:
        return "One-Time Buyer"

customer_freq['Segment'] = customer_freq['Purchase Count'].apply(segment)
customer_freq.head()

# 📌 Step 7: Plot Segmentation
plt.figure(figsize=(7,5))
sns.countplot(data=customer_freq, x='Segment')
plt.title("Customer Segmentation by Purchase Frequency")
plt.xlabel("Segment")
plt.ylabel("Count")
plt.show()

# 📌 Step 8: Time-Series Sales Trend
monthly_sales = df.groupby(['Year','Month'])['Amount Spent'].sum().reset_index()

plt.figure(figsize=(10,5))
plt.plot(monthly_sales['Amount Spent'])
plt.title("Monthly Sales Trend")
plt.xlabel("Month Index")
plt.ylabel("Sales Amount")
plt.show()

# 📌 Step 9: Top Products
top_products = df.groupby("Product Name")['Amount Spent'].sum().sort_values(ascending=False).head(10)
print(top_products)

plt.figure(figsize=(10,5))
top_products.plot(kind='bar')
plt.title("Top 10 Revenue-Generating Products")
plt.ylabel("Total Revenue")
plt.show()

# 📌 Step 10: Category Performance
category_sales = df.groupby("Product Category")['Amount Spent'].sum()

plt.figure(figsize=(8,5))
category_sales.plot(kind='bar')
plt.title("Sales by Category")
plt.ylabel("Revenue")
plt.show()

# 📌 Step 11: Basic CLV (Customer Lifetime Value)
CLV = df.groupby("Customer ID")['Amount Spent'].sum().reset_index().sort_values(by='Amount Spent', ascending=False)
CLV.head()

# -------------------------------------------
# END OF ANALYSIS
# -------------------------------------------
