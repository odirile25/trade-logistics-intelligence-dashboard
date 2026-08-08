-- What are the average shipment weight and distance
-- for on-time and late shipments

SELECT
    "On_Time",
    ROUND(AVG("Weight_kg")::numeric, 2) AS average_weight,
    ROUND(AVG("Distance_km")::numeric, 2) AS average_distance
FROM shipments
GROUP BY "On_Time"
ORDER BY "On_Time";