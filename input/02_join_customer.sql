SELECT
  o.id AS order_id,
  c.name AS customer_name,
  p.name AS product_name,
  o.total_amount
FROM orders o
JOIN customers c ON c.id = o.customer_id
JOIN products p ON p.id = o.product_id;
