SELECT
  o.id AS order_id,
  o.customer_id,
  o.product_id,
  o.total_amount,
  o.created_at
FROM orders o;

SELECT
  o.id AS order_id,
  c.name AS customer_name,
  p.name AS product_name,
  o.total_amount
FROM orders o
JOIN customers c ON c.id = o.customer_id
JOIN products p ON p.id = o.product_id;

SELECT
  c.region,
  COUNT(*) AS total_orders,
  SUM(o.total_amount) AS total_revenue
FROM orders o
JOIN customers c ON c.id = o.customer_id
GROUP BY c.region
ORDER BY total_revenue DESC;
