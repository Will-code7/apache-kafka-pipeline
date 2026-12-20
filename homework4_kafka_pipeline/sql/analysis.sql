-- Homework 4: Sales data analysis
-- Import data/sales.csv into a table named sales first.

-- 1. Total revenue
SELECT SUM(revenue) AS total_revenue
FROM sales;

-- 2. Revenue by region
SELECT region, SUM(revenue) AS revenue_by_region
FROM sales
GROUP BY region
ORDER BY revenue_by_region DESC;

-- 3. Best-selling product by quantity
SELECT product, SUM(quantity) AS units_sold
FROM sales
GROUP BY product
ORDER BY units_sold DESC;

-- 4. Average order revenue
SELECT AVG(revenue) AS average_order_revenue
FROM sales;

-- 5. Sales by date
SELECT sale_date, SUM(revenue) AS daily_revenue
FROM sales
GROUP BY sale_date
ORDER BY sale_date;
