CREATE DATABASE IF NOT EXISTS retention_lab;
USE retention_lab;
CREATE TABLE IF NOT EXISTS retail_orders (
 buyer INT NOT NULL, invoice VARCHAR(25) PRIMARY KEY,
 purchased DATE NOT NULL, gbp DECIMAL(16,2) NOT NULL
);
