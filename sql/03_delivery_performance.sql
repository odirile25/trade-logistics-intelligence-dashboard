-- How many shipments werer delivered on time vs late?

SELECT "On_Time",
COUNT(*) AS shipment_count
FROM shipments
GROUP BY "On_Time"
ORDER BY shipment_count DESC;

SELECT "Shipment_Type",
"On_Time",
COUNT(*) AS shipment_count
FROM shipments
GROUP BY "Shipment_Type", "On_Time"
ORDER BY "Shipment_Type", shipment_count DESC;


-- What is the on-time delivery rate for each transport method?

SELECT
    "Shipment_Type",
    COUNT(*) AS total_shipments,
    SUM(CASE WHEN "On_Time" = 'On Time' THEN 1 ELSE 0 END) AS on_time_shipments,
    ROUND(
        SUM(CASE WHEN "On_Time" = 'On Time' THEN 1 ELSE 0 END) * 100.0
        / COUNT(*),
        2
    ) AS on_time_rate
FROM shipments
GROUP BY "Shipment_Type"
ORDER BY on_time_rate DESC;