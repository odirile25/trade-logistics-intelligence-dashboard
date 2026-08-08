--which shipment method is used most frequesntly?

SELECT Shipment_Type, 
COUNT(*) AS shipment_count

FROM shipments
GROUP BY shipment_type
ORDER BY shipment_count DESC;