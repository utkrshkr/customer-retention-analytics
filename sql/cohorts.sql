-- PostgreSQL. One row per buyer per active month, including first observed month.
-- Exclude the final partial month and show zeroes only for observable months.
WITH months AS (
 SELECT DISTINCT buyer, DATE_TRUNC('month', purchased)::date AS activity
 FROM retail_orders
 WHERE purchased < (SELECT DATE_TRUNC('month', MAX(purchased)) FROM retail_orders)
), assigned AS (
 SELECT buyer, activity, MIN(activity) OVER (PARTITION BY buyer) AS cohort
 FROM months
), sizes AS (
 SELECT cohort, COUNT(*) AS buyers FROM assigned WHERE activity = cohort GROUP BY cohort
), grid AS (
 SELECT s.*, m.activity::date AS activity
 FROM sizes s CROSS JOIN LATERAL generate_series(
   s.cohort, (SELECT MAX(activity) FROM months), INTERVAL '1 month'
 ) AS m(activity)
), counts AS (
 SELECT g.cohort, g.activity, g.buyers, COUNT(a.buyer) AS active
 FROM grid g LEFT JOIN assigned a ON a.cohort=g.cohort AND a.activity=g.activity
 GROUP BY g.cohort,g.activity,g.buyers
)
SELECT cohort, activity, (ROW_NUMBER() OVER (PARTITION BY cohort ORDER BY activity)-1) AS month_index,
 buyers, active, ROUND(100.0*active/buyers,2) AS active_pct
FROM counts ORDER BY cohort,activity;
