WITH history AS (
 SELECT buyer, MAX(purchased) AS last_day, COUNT(*) AS invoices, SUM(gbp) AS gross_gbp
 FROM retail_orders WHERE purchased < (SELECT cutoff_day FROM study_settings)
 GROUP BY buyer HAVING MAX(purchased) >= (SELECT start_day FROM study_settings)
), later AS (
 SELECT DISTINCT buyer FROM retail_orders
 WHERE purchased >= (SELECT cutoff_day FROM study_settings) AND purchased < (SELECT stop_day FROM study_settings)
), labeled AS (
 SELECT CASE WHEN h.invoices > 1 THEN 'Repeat' ELSE 'Single' END AS segment,
 CASE WHEN h.last_day >= (SELECT recent_day FROM study_settings) THEN '01-30 days' ELSE '31-90 days' END AS recency,
 h.gross_gbp, CASE WHEN l.buyer IS NULL THEN 0 ELSE 1 END AS came_back
 FROM history h LEFT JOIN later l ON h.buyer = l.buyer
)
SELECT segment, recency, COUNT(*) AS buyers, SUM(came_back) AS returns90,
 ROUND(SUM(gross_gbp),2) AS gross_gbp, COUNT(*)-SUM(came_back) AS inactive,
 ROUND(100.0*(COUNT(*)-SUM(came_back))/NULLIF(COUNT(*),0),2) AS inactive_pct
FROM labeled GROUP BY segment,recency ORDER BY segment,recency;
