-- Total orders
SELECT COUNT(*) AS total_orders
FROM orders;

-- Orders by status
SELECT
    order_status,
    COUNT(*) AS total
FROM orders
GROUP BY order_status
ORDER BY total DESC;

-- Total product revenue
SELECT
    ROUND(SUM(price), 2) AS total_revenue
FROM order_items;

-- Average merchandise revenue per order across all order statuses
SELECT
    ROUND(SUM(price) / COUNT(DISTINCT order_id), 2)
    AS average_order_value
FROM order_items;

-- Monthly revenue
SELECT
    strftime('%Y-%m', o.order_purchase_timestamp) AS month,
    ROUND(SUM(oi.price), 2) AS revenue
FROM orders o
JOIN order_items oi
    ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY month
ORDER BY month;

-- Top 10 product categories by revenue
SELECT
    p.product_category_name,
    ROUND(SUM(oi.price), 2) AS total_revenue
FROM order_items oi
JOIN products p
    ON oi.product_id = p.product_id
JOIN orders o
    ON oi.order_id = o.order_id
WHERE o.order_status = 'delivered'
GROUP BY p.product_category_name
ORDER BY total_revenue DESC
LIMIT 10;

-- Top 10 product categories by revenue

SELECT
    COALESCE(c.product_category_name_english,
             p.product_category_name) AS category,
    ROUND(SUM(oi.price), 2) AS revenue,
    COUNT(DISTINCT oi.order_id) AS total_orders

FROM order_items oi

JOIN products p
    ON oi.product_id = p.product_id

JOIN orders o
    ON oi.order_id = o.order_id

LEFT JOIN categories c
    ON p.product_category_name = c.product_category_name

WHERE o.order_status = 'delivered'

GROUP BY category

ORDER BY revenue DESC

LIMIT 10;

-- Category-level average merchandise revenue per delivered order

SELECT
    COALESCE(c.product_category_name_english,
             p.product_category_name) AS category,
    ROUND(SUM(oi.price), 2) AS revenue,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(
        SUM(oi.price) / COUNT(DISTINCT oi.order_id), 2
    ) AS average_order_value

FROM order_items oi

JOIN products p
    ON oi.product_id = p.product_id

JOIN orders o
    ON oi.order_id = o.order_id

LEFT JOIN categories c
    ON p.product_category_name = c.product_category_name

WHERE o.order_status = 'delivered'

GROUP BY category

ORDER BY average_order_value DESC;
