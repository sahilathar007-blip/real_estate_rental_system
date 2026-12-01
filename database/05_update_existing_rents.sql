
USE real_estate_db;

-- 1. Update Property Rents & Deposits by City
UPDATE PROPERTY SET monthly_rent = 22000.00, security_deposit_amount = 44000.00 WHERE property_id = 1; -- Lucknow
UPDATE PROPERTY SET monthly_rent = 125000.00, security_deposit_amount = 300000.00 WHERE property_id = 2; -- Mumbai
UPDATE PROPERTY SET monthly_rent = 150000.00, security_deposit_amount = 350000.00 WHERE property_id = 3; -- Delhi
UPDATE PROPERTY SET monthly_rent = 68000.00, security_deposit_amount = 150000.00 WHERE property_id = 4; -- Bengaluru
UPDATE PROPERTY SET monthly_rent = 42000.00, security_deposit_amount = 84000.00 WHERE property_id = 5; -- Gurugram
UPDATE PROPERTY SET monthly_rent = 36000.00, security_deposit_amount = 72000.00 WHERE property_id = 6; -- Noida
UPDATE PROPERTY SET monthly_rent = 26000.00, security_deposit_amount = 52000.00 WHERE property_id = 7; -- Jaipur
UPDATE PROPERTY SET monthly_rent = 38000.00, security_deposit_amount = 76000.00 WHERE property_id = 8; -- Pune

-- 2. Update Lease Agreement Amounts
UPDATE LEASE SET rent_amount = 22000.00, deposit_required = 44000.00 WHERE lease_id = 1;
UPDATE LEASE SET rent_amount = 125000.00, deposit_required = 300000.00 WHERE lease_id = 2;
UPDATE LEASE SET rent_amount = 150000.00, deposit_required = 350000.00 WHERE lease_id = 3;
UPDATE LEASE SET rent_amount = 26000.00, deposit_required = 52000.00 WHERE lease_id = 4;

-- 3. Update Security Deposits Escrow Table
UPDATE SECURITY_DEPOSIT SET total_deposit_amount = 44000.00, paid_amount = 44000.00 WHERE lease_id = 1;
UPDATE SECURITY_DEPOSIT SET total_deposit_amount = 300000.00, paid_amount = 300000.00 WHERE lease_id = 2;
UPDATE SECURITY_DEPOSIT SET total_deposit_amount = 350000.00, paid_amount = 350000.00 WHERE lease_id = 3;
UPDATE SECURITY_DEPOSIT SET total_deposit_amount = 52000.00, paid_amount = 52000.00 WHERE lease_id = 4;

-- 4. Update Rent Payments Table
UPDATE RENT_PAYMENT SET amount_due = 22000.00, amount_paid = 22000.00 WHERE payment_id = 1;
UPDATE RENT_PAYMENT SET amount_due = 22000.00, amount_paid = 22000.00 WHERE payment_id = 2;
UPDATE RENT_PAYMENT SET amount_due = 22000.00, amount_paid = 0.00 WHERE payment_id = 3; -- Overdue
UPDATE RENT_PAYMENT SET amount_due = 125000.00, amount_paid = 0.00 WHERE payment_id = 4; -- Upcoming
UPDATE RENT_PAYMENT SET amount_due = 150000.00, amount_paid = 150000.00 WHERE payment_id = 5;
UPDATE RENT_PAYMENT SET amount_due = 150000.00, amount_paid = 150000.00 WHERE payment_id = 6;
UPDATE RENT_PAYMENT SET amount_due = 26000.00, amount_paid = 26000.00 WHERE payment_id = 7;

SELECT 'MySQL Rents successfully updated to Indian Rupee amounts!' AS Result;
