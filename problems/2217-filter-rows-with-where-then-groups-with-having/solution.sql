-- Repeat buyers by completed orders
SELECT
customer_id,
COUNT(status) AS completed_orders,
SUM(amount) AS total_spent
FROM orders
WHERE status = 'completed'
GROUP BY customer_id
HAVING COUNT(status) >= 2 AND SUM(amount) >= 100;
