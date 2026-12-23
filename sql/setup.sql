CREATE DATABASE IF NOT EXISTS retention_lab;
USE retention_lab;
CREATE TABLE IF NOT EXISTS retail_orders (
 buyer INT NOT NULL, invoice VARCHAR(25) PRIMARY KEY,
 purchased DATE NOT NULL, gbp DECIMAL(16,2) NOT NULL
);
-- Import the single row of outputs/settings.csv once.
CREATE TABLE IF NOT EXISTS study_settings (
 start_day DATE, recent_day DATE, cutoff_day DATE PRIMARY KEY, stop_day DATE
);
