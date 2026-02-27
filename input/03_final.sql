SELECT
  c.region,
  COUNT(*) AS total_orders,
  SUM(o.total_amount) AS total_revenue
FROM orders o
JOIN customers c ON c.id = o.customer_id
GROUP BY c.region
ORDER BY total_revenue DESC;
