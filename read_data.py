import pandas as pd

# Read the CSV file
df = pd.read_csv("dataset/sales_data.csv")

# Display the first five rows
print(df.head())

# Convert Order_Date into datetime format
df["Order_Date"] = pd.to_datetime(df["Order_Date"])

# Check updated data types
print("\nUpdated Dataset Information:")
df.info()

# Display number of rows and columns
print("\nDataset Shape:")
print(df.shape)

# Display column names
print("\nColumn Names:")
print(df.columns)

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate records
print("\nDuplicate Records:")
print(df.duplicated().sum())

# Check duplicate Order IDs
print("\nDuplicate Order IDs:")
print(df["Order_ID"].duplicated().sum())


# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Unit_Price"]

# Calculate Profit
df["Profit"] = df["Quantity"] * (df["Unit_Price"] - df["Unit_Cost"])

# Display calculated columns
print("\nProduct-wise Revenue and Profit:")
print(df[["Order_ID", "Product", "Quantity", "Revenue", "Profit"]])

# Calculate total revenue
total_revenue = df["Revenue"].sum()

# Calculate total profit
total_profit = df["Profit"].sum()

print("\nTotal Revenue:", total_revenue)
print("Total Profit:", total_profit)


# Product-wise Sales Analysis

product_analysis = df.groupby("Product").agg(
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum")
)

print("\nProduct-wise Sales Analysis:")
print(product_analysis)

# Product with highest revenue
print("\nHighest Revenue Product:")
print(product_analysis["Total_Revenue"].idxmax())

# Product with highest profit
print("\nHighest Profit Product:")
print(product_analysis["Total_Profit"].idxmax())

# Best-selling product by quantity
print("\nBest Selling Product:")
print(product_analysis["Total_Quantity"].idxmax())



# Region-wise Sales Analysis

region_analysis = df.groupby("Region").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum")
)

print("\nRegion-wise Sales Analysis:")
print(region_analysis)

# Region with highest revenue
print("\nHighest Revenue Region:")
print(region_analysis["Total_Revenue"].idxmax())

# Region with highest profit
print("\nHighest Profit Region:")
print(region_analysis["Total_Profit"].idxmax())




# Extract month number
df["Month_Number"] = df["Order_Date"].dt.month

# Monthly Sales Analysis
monthly_analysis = df.groupby("Month_Number").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum")
)

# Sort months chronologically
monthly_analysis = monthly_analysis.sort_index()

# Display results
print("\nMonthly Sales Analysis:")
print(monthly_analysis)



# Payment Mode Analysis

payment_analysis = df.groupby("Payment_Mode").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Revenue=("Revenue", "sum")
)

print("\nPayment Mode Analysis:")
print(payment_analysis)

# Most frequently used payment mode
print("\nMost Popular Payment Mode:")
print(payment_analysis["Total_Orders"].idxmax())

# Payment mode generating highest revenue
print("\nHighest Revenue Payment Mode:")
print(payment_analysis["Total_Revenue"].idxmax())


# ----------------------------------
# 1. Category-wise Sales Analysis
# ----------------------------------

category_analysis = df.groupby("Category").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Quantity=("Quantity", "sum"),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum")
)

category_analysis = category_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)
print("\nCategory-wise Sales Analysis:")
print(category_analysis)


# ----------------------------------
# 2. Customer-wise Sales Analysis
# ----------------------------------

customer_analysis = df.groupby("Customer").agg(
    Total_Orders=("Order_ID", "count"),
    Total_Revenue=("Revenue", "sum"),
    Total_Profit=("Profit", "sum")
)

customer_analysis = customer_analysis.sort_values(
    by="Total_Revenue",
    ascending=False
)

print("\nCustomer-wise Sales Analysis:")
print(customer_analysis)


# ----------------------------------
# 3. Business Performance Metrics
# ----------------------------------

profit_margin = (total_profit / total_revenue) * 100

average_order_value = total_revenue / df["Order_ID"].nunique()

unique_customers = df["Customer"].nunique()

print("\nBusiness Performance Metrics:")
print("Profit Margin:", round(profit_margin, 2), "%")
print("Average Order Value:", round(average_order_value, 2))
print("Unique Customers:", unique_customers)

