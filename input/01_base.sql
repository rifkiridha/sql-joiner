SELECT
  o.id AS order_id,
  o.customer_id,
  o.product_id,
  o.total_amount,
  o.created_at
FROM orders o;
