-- Create database
CREATE DATABASE sales_db;

-- Create table
CREATE TABLE orders (
    order_id INT PRIMARY KEY,
    customer_name VARCHAR(100),
    amount DECIMAL(10,2),
    order_date DATE
);

-- Insert sample data
INSERT INTO orders VALUES
(1, 'Alice', 120.50, '2025-01-10'),
(2, 'Bob', 540.00, '2025-01-11'),
(3, 'Charlie', 250.75, '2025-01-12');

-- A sample stored procedure
CREATE PROCEDURE GetHighValueOrders(IN min_amount DECIMAL(10,2))
BEGIN
    SELECT order_id, customer_name, amount
    FROM orders
    WHERE amount > min_amount;
END;
