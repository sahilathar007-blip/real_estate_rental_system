-- ============================================================================
-- COLLEGE INTERNAL EXAM & VIVA SQL CHEAT SHEET
-- Real Estate Property and Rental Management System
-- Primary Syllabus Coverage:
-- 1. DDL & Constraints
-- 2. Multi-Table Joins & Aggregations
-- 3. Date Functions & Date Arithmetic
-- 4. Subqueries & Correlated Subqueries
-- 5. Window Functions & Ranking
-- 6. ACID Transactions & Savepoints
-- 7. Advanced Challenge Demonstration (Overlapping Lease Prevention)
-- ============================================================================

USE real_estate_db;

-- ----------------------------------------------------------------------------
-- 1. SYLLABUS: MULTI-TABLE JOINS (INNER, LEFT, MULTI-WAY)
-- ----------------------------------------------------------------------------

-- Q1: List all properties with their type, owner name, assigned agent, and current rent.
SELECT 
    p.property_id,
    p.title AS property_title,
    pt.type_name AS property_type,
    CONCAT(o.first_name, ' ', o.last_name) AS owner_name,
    CONCAT(a.first_name, ' ', a.last_name) AS agent_name,
    p.city,
    p.monthly_rent,
    p.availability_status
FROM PROPERTY p
INNER JOIN PROPERTY_TYPE pt ON p.type_id = pt.type_id
INNER JOIN OWNER o ON p.owner_id = o.owner_id
LEFT JOIN AGENT a ON p.agent_id = a.agent_id;

-- Q2: Find all active leases along with tenant name, property address, and remaining lease days.
SELECT 
    l.lease_id,
    p.title AS property_name,
    CONCAT(t.first_name, ' ', t.last_name) AS tenant_name,
    t.phone AS tenant_phone,
    l.start_date,
    l.end_date,
    DATEDIFF(l.end_date, CURDATE()) AS days_remaining,
    l.rent_amount
FROM LEASE l
JOIN PROPERTY p ON l.property_id = p.property_id
JOIN TENANT t ON l.primary_tenant_id = t.tenant_id
WHERE l.lease_status = 'ACTIVE'
ORDER BY days_remaining ASC;


-- ----------------------------------------------------------------------------
-- 2. SYLLABUS: DATE FUNCTIONS & DATE ARITHMETIC
-- ----------------------------------------------------------------------------

-- Q3: Find leases that are expiring within the next 30 days (or today).
SELECT 
    l.lease_id,
    p.title,
    CONCAT(t.first_name, ' ', t.last_name) AS tenant_name,
    l.end_date,
    CASE 
        WHEN l.end_date = CURDATE() THEN 'EXPIRES TODAY!'
        WHEN l.end_date < CURDATE() THEN 'ALREADY EXPIRED'
        ELSE CONCAT(DATEDIFF(l.end_date, CURDATE()), ' days left')
    END AS urgency_status
FROM LEASE l
JOIN PROPERTY p ON l.property_id = p.property_id
JOIN TENANT t ON l.primary_tenant_id = t.tenant_id
WHERE l.lease_status = 'ACTIVE' 
  AND l.end_date BETWEEN CURDATE() AND DATE_ADD(CURDATE(), INTERVAL 30 DAY);

-- Q4: Monthly Rental Revenue Trend (Aggregated by Year-Month).
SELECT 
    DATE_FORMAT(payment_date, '%Y-%m') AS payment_month,
    COUNT(payment_id) AS total_transactions,
    SUM(amount_paid) AS monthly_revenue
FROM RENT_PAYMENT
WHERE payment_status = 'PAID' AND payment_date IS NOT NULL
GROUP BY DATE_FORMAT(payment_date, '%Y-%m')
ORDER BY payment_month DESC;


-- ----------------------------------------------------------------------------
-- 3. SYLLABUS: AGGREGATIONS & GROUP BY WITH HAVING
-- ----------------------------------------------------------------------------

-- Q5: Property Occupancy summary by City.
SELECT 
    city,
    COUNT(*) AS total_properties,
    SUM(CASE WHEN availability_status = 'OCCUPIED' THEN 1 ELSE 0 END) AS occupied_units,
    SUM(CASE WHEN availability_status = 'AVAILABLE' THEN 1 ELSE 0 END) AS available_units,
    ROUND(AVG(monthly_rent), 2) AS average_rent
FROM PROPERTY
GROUP BY city
HAVING COUNT(*) >= 1;

-- Q6: Owners earning more than ₹20,000 in gross rent collections.
SELECT 
    o.owner_id,
    CONCAT(o.first_name, ' ', o.last_name) AS owner_name,
    COUNT(DISTINCT p.property_id) AS properties_owned,
    SUM(rp.amount_paid) AS total_gross_earnings
FROM OWNER o
JOIN PROPERTY p ON o.owner_id = p.owner_id
JOIN LEASE l ON p.property_id = l.property_id
JOIN RENT_PAYMENT rp ON l.lease_id = rp.lease_id
WHERE rp.payment_status = 'PAID'
GROUP BY o.owner_id, o.first_name, o.last_name
HAVING total_gross_earnings > 20000.00;


-- ----------------------------------------------------------------------------
-- 4. SYLLABUS: SUBQUERIES (CORRELATED, IN, NOT EXISTS)
-- ----------------------------------------------------------------------------

-- Q7: Find all properties that currently have NO active lease (Vacant properties).
SELECT property_id, title, city, monthly_rent
FROM PROPERTY p
WHERE NOT EXISTS (
    SELECT 1 
    FROM LEASE l 
    WHERE l.property_id = p.property_id 
      AND l.lease_status = 'ACTIVE'
);

-- Q8: Find tenants who have never had any overdue rent payment.
SELECT tenant_id, first_name, last_name, email, phone
FROM TENANT
WHERE tenant_id NOT IN (
    SELECT DISTINCT l.primary_tenant_id
    FROM LEASE l
    JOIN RENT_PAYMENT rp ON l.lease_id = rp.lease_id
    WHERE rp.payment_status = 'OVERDUE'
);


-- ----------------------------------------------------------------------------
-- 5. SYLLABUS: ADVANCED WINDOW FUNCTIONS (MySQL 8.0+)
-- ----------------------------------------------------------------------------

-- Q9: Rank properties by rent within each property type.
SELECT 
    p.property_id,
    p.title,
    pt.type_name,
    p.monthly_rent,
    DENSE_RANK() OVER (PARTITION BY p.type_id ORDER BY p.monthly_rent DESC) AS rent_rank_in_category
FROM PROPERTY p
JOIN PROPERTY_TYPE pt ON p.type_id = pt.type_id;


-- ----------------------------------------------------------------------------
-- 6. SYLLABUS: ACID TRANSACTIONS, COMMIT, AND ROLLBACK
-- ----------------------------------------------------------------------------

-- Q10: Demonstrate manual ACID Transaction with Savepoint.
START TRANSACTION;

-- Step 1: Record a new maintenance expense
INSERT INTO MAINTENANCE_REQUEST (property_id, tenant_id, issue_title, description, priority, status, estimated_cost, actual_cost, resolved_date)
VALUES (1, 1, 'Emergency Electrical Fuse Replacement', 'Sparking detected in kitchen panel.', 'EMERGENCY', 'RESOLVED', 350.00, 350.00, NOW());

SAVEPOINT sp_after_maintenance;

-- Step 2: Tentatively apply deduction to security deposit
UPDATE SECURITY_DEPOSIT
SET deductions = deductions + 350.00,
    deduction_reason = 'Electrical repair caused by tenant appliance overload'
WHERE lease_id = 1;

-- If owner decides to absorb the cost instead, we roll back to savepoint!
ROLLBACK TO SAVEPOINT sp_after_maintenance;

-- Commit the maintenance record while leaving the deposit intact
COMMIT;


-- ----------------------------------------------------------------------------
-- 7. ADVANCED CHALLENGE TEST CASE:
-- Try to insert an overlapping active lease on Property #1 (Already leased till 2026-12-31)
-- Expected Outcome: MySQL aborts query and throws SQLSTATE 45000!
-- ----------------------------------------------------------------------------

-- This will FAIL with:
-- "INTEGRITY ERROR: Overlapping active lease detected for this property! Two active tenants cannot hold the same unit concurrently."
/*
INSERT INTO LEASE (
    property_id, primary_tenant_id, agent_id,
    start_date, end_date, rent_amount, deposit_required,
    payment_due_day, lease_status
) VALUES (
    1, 2, 1,
    '2026-06-01', '2027-05-31', 1500.00, 3000.00,
    1, 'ACTIVE'
);
*/

-- ----------------------------------------------------------------------------
-- 8. TEST STORED PROCEDURE: sp_create_lease_transaction
-- ----------------------------------------------------------------------------
-- Calling the stored procedure for an available property (Property #4):
CALL sp_create_lease_transaction(
    4,                  -- property_id (Emerald Lake Villa)
    6,                  -- tenant_id (Sarah Jenkins)
    1,                  -- agent_id (Jacob Jones)
    '2026-12-01',       -- start_date
    '2027-11-30',       -- end_date
    3200.00,            -- rent
    6400.00,            -- deposit
    1,                  -- due day
    @out_lease_id,
    @out_status
);

SELECT @out_lease_id AS created_lease_id, @out_status AS execution_result;
