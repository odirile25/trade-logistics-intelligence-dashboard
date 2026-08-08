SELECT Customer_segment,
COUNT(*) AS shipment_count

FROM shipments
GROUP BY Customer_segment
ORDER BY shipment_count DESC;