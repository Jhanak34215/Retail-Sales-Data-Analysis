from pathlib import Path
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data" / "retail_sales.csv"
OUT = ROOT / "outputs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)
df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")
df["Region"] = df["Region"].fillna("Unknown")
df = df.drop_duplicates(subset=["Order_ID"])
df = df.dropna(subset=["Order_Date", "Product", "Quantity", "Unit_Price_INR"])
df["Month"] = df["Order_Date"].dt.to_period("M").astype(str)

# Store cleaned data in SQLite and run SQL aggregation queries.
db_path = OUT / "retail_sales.db"
with sqlite3.connect(db_path) as conn:
    df.to_sql("sales", conn, if_exists="replace", index=False)
    monthly = pd.read_sql_query("""
        SELECT Month, ROUND(SUM(Revenue_INR), 2) AS Revenue_INR
        FROM sales GROUP BY Month ORDER BY Month
    """, conn)
    products = pd.read_sql_query("""
        SELECT Product, ROUND(SUM(Revenue_INR), 2) AS Revenue_INR,
               SUM(Quantity) AS Units_Sold
        FROM sales GROUP BY Product ORDER BY Revenue_INR DESC
    """, conn)
    regions = pd.read_sql_query("""
        SELECT Region, ROUND(SUM(Revenue_INR), 2) AS Revenue_INR
        FROM sales GROUP BY Region ORDER BY Revenue_INR DESC
    """, conn)

monthly.to_csv(OUT/"monthly_revenue.csv", index=False)
products.to_csv(OUT/"product_performance.csv", index=False)
regions.to_csv(OUT/"regional_performance.csv", index=False)

# Charts
plt.figure(figsize=(9,4.5))
plt.plot(monthly["Month"], monthly["Revenue_INR"], marker="o")
plt.xticks(rotation=45, ha="right")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month"); plt.ylabel("Revenue (INR)")
plt.tight_layout(); plt.savefig(OUT/"monthly_revenue.png", dpi=160); plt.close()

plt.figure(figsize=(8,4.5))
plt.bar(products["Product"], products["Revenue_INR"])
plt.xticks(rotation=25, ha="right")
plt.title("Revenue by Product")
plt.xlabel("Product"); plt.ylabel("Revenue (INR)")
plt.tight_layout(); plt.savefig(OUT/"product_revenue.png", dpi=160); plt.close()

# Summary metrics
summary = pd.DataFrame([{
    "Total_Orders": int(df["Order_ID"].nunique()),
    "Total_Units_Sold": int(df["Quantity"].sum()),
    "Total_Revenue_INR": round(float(df["Revenue_INR"].sum()), 2),
    "Average_Order_Value_INR": round(float(df["Revenue_INR"].mean()), 2),
    "Top_Product_By_Revenue": str(products.iloc[0]["Product"])
}])
summary.to_csv(OUT/"key_metrics.csv", index=False)
print(summary.to_string(index=False))
print(f"\nAnalysis complete. Outputs saved in: {OUT}")
