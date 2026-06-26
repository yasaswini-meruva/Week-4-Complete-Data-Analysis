import pandas as pd
import matplotlib.pyplot as plt

print("===== COMPLETE DATA ANALYSIS PROJECT =====\n")

# Load dataset
df = pd.read_csv("data/sales_data.csv")

# Dataset Information
print("Dataset Shape:", df.shape)
print("\nColumns:")
print(df.columns)

# Missing Values
print("\nMissing Values:")
print(df.isnull().sum())

# Analysis
total_sales = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
highest_sale = df["Total_Sales"].max()
best_product = df.groupby("Product")["Total_Sales"].sum().idxmax()

print("\n===== REPORT =====")
print(f"Total Sales: {total_sales}")
print(f"Average Sales: {average_sales:.2f}")
print(f"Highest Sale: {highest_sale}")
print(f"Best Selling Product: {best_product}")

# -------------------------
# BAR CHART
# -------------------------

product_sales = df.groupby("Product")["Total_Sales"].sum()

plt.figure(figsize=(8,5))
plt.bar(product_sales.index, product_sales.values)
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/bar_chart.png")
plt.show()

# -------------------------
# LINE CHART
# -------------------------

daily_sales = df.groupby("Date")["Total_Sales"].sum()

plt.figure(figsize=(10,5))
plt.plot(daily_sales.index, daily_sales.values, marker="o")
plt.title("Sales Over Time")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/line_chart.png")
plt.show()

# -------------------------
# PIE CHART
# -------------------------

region_sales = df.groupby("Region")["Total_Sales"].sum()

plt.figure(figsize=(7,7))
plt.pie(
    region_sales.values,
    labels=region_sales.index,
    autopct="%1.1f%%",
    startangle=90
)
plt.title("Sales by Region")
plt.savefig("visualizations/pie_chart.png")
plt.show()

print("\nCharts saved successfully!")
print("\n===== PROJECT COMPLETED =====")