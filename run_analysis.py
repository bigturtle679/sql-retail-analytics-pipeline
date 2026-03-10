import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# create charts folder if it doesn't exist
os.makedirs("charts", exist_ok=True)

# connect to SQLite database
conn = sqlite3.connect("sales.db")

query_category = """
SELECT category, SUM(sales) AS revenue
FROM sales
GROUP BY category
ORDER BY revenue DESC
"""

df_category = pd.read_sql_query(query_category, conn)

plt.figure(figsize=(8,5))
sns.barplot(data=df_category, x="category", y="revenue")
plt.title("Revenue by Category")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("charts/category_revenue.png")
plt.close()

query_region = """
SELECT region, SUM(sales) AS revenue
FROM sales
GROUP BY region
ORDER BY revenue DESC
"""

df_region = pd.read_sql_query(query_region, conn)

plt.figure(figsize=(8,5))
sns.barplot(data=df_region, x="region", y="revenue")
plt.title("Revenue by Region")
plt.tight_layout()
plt.savefig("charts/region_revenue.png")
plt.close()

query_subcategory = """
SELECT "sub-category" AS sub_category,
SUM(sales) AS total_sales
FROM sales
GROUP BY "sub-category"
ORDER BY total_sales DESC
LIMIT 10
"""

df_subcategory = pd.read_sql_query(query_subcategory, conn)

plt.figure(figsize=(10,5))
sns.barplot(data=df_subcategory, x="total_sales", y="sub_category", palette="viridis")
plt.title("Top 10 Sub-Categories by Revenue")
plt.xlabel("Total Revenue")
plt.ylabel("Sub Category")
plt.tight_layout()
plt.savefig("charts/top_subcategories.png")
plt.close()

# close database connection
conn.close()

print("Charts generated successfully.")