-- Retail Sales Analytics Queries


-- Total Revenue
SELECT SUM(Sales) AS total_revenue
FROM sales;


-- Revenue by Category
SELECT Category, SUM(Sales) AS revenue
FROM sales
GROUP BY Category
ORDER BY revenue DESC;


-- Revenue by Region
SELECT Region, SUM(Sales) AS revenue
FROM sales
GROUP BY Region
ORDER BY revenue DESC;


-- Monthly Revenue Trend
SELECT strftime('%Y-%m', "Order Date") AS month,
SUM(Sales) AS revenue
FROM sales
GROUP BY month
ORDER BY month;


-- Top Sub-Categories by Revenue
SELECT "Sub-Category",
SUM(Sales) AS total_sales
FROM sales
GROUP BY "Sub-Category"
ORDER BY total_sales DESC
LIMIT 10;