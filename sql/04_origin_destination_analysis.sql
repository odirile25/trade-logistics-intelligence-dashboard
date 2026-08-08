-- Which cities generate the highest shipment volumes?

SELECT "Origin_City",
COUNT(*) AS Highest_shipment

FROM shipment
GROUP BY "Origin_City"
ORDER BY Highest_shipment;


-- Which destination cities receive the highest shipment volumes?

SELECT "Destination_City",
COUNT(*) AS shipment_count
FROM shipments
GROUP BY "Destination_City"
ORDER BY shipment_count DESC;