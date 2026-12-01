USE real_estate_db;

SELECT property_id, title, city, monthly_rent, availability_status 
FROM PROPERTY 
ORDER BY property_id DESC;