-- WEEK 2: SQL FOR DATA ANALYSIS

-- TASK 1: Top 10 Customers by Revenue

SELECT
    customer_name,
    SUM(total_price) AS total_revenue
FROM retail_sales
GROUP BY customer_name
ORDER BY total_revenue DESC
LIMIT 10;


-- TASK 2: Average Order Value

SELECT
    AVG(total_price) AS average_order_value
FROM retail_sales;