
CREATE TABLE IF NOT EXISTS orders_data (
    order_id VARCHAR(255) PRIMARY KEY,
    customer_id INT,
    product_id INT,
    quantity INT,
    unit_price NUMERIC(10, 2),
    order_date TIMESTAMP,
    customer_name VARCHAR(255),
    email VARCHAR(255),
    order_value_usd NUMERIC(10, 2)
);
