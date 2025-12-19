
SELECT status, AVG(processing_time) AS avg_time
FROM orders
GROUP BY status;
