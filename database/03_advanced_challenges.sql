-- ============================================================================
-- ADVANCED CHALLENGE & PL/SQL LOGIC:
-- 1. Prevent Overlapping Active Leases (Triggers & Exception Handling)
-- 2. Consistency across Deposits, Rent Payments, and Property Statuses
-- 3. Stored Procedures with ACID Transactions & Error Handlers
-- 4. Analytical Views for Reporting (Owner Income & Occupancy)
-- ============================================================================

USE real_estate_db;

-- ----------------------------------------------------------------------------
-- PART A: ANALYTICAL VIEWS (Syllabus: Views & Reporting)
-- ----------------------------------------------------------------------------

-- View 1: Owner Income Summary (Gross rent collected, maintenance cost, agent fees, net profit)
DROP VIEW IF EXISTS vw_owner_income_report;
CREATE VIEW vw_owner_income_report AS
SELECT 
    o.owner_id,
    CONCAT(o.first_name, ' ', o.last_name) AS owner_name,
    o.email AS owner_email,
    COUNT(DISTINCT p.property_id) AS total_properties,
    COALESCE(SUM(rp.amount_paid), 0.00) AS total_rent_collected,
    COALESCE(SUM(mr.actual_cost), 0.00) AS total_maintenance_spent,
    -- Agent Commission calculation (approx based on rent collected)
    COALESCE(SUM(rp.amount_paid * (COALESCE(a.commission_rate, 0.00) / 100)), 0.00) AS total_agent_commission,
    -- Net Income = Rent - Maintenance - Commission
    COALESCE(SUM(rp.amount_paid), 0.00) - 
    COALESCE(SUM(mr.actual_cost), 0.00) - 
    COALESCE(SUM(rp.amount_paid * (COALESCE(a.commission_rate, 0.00) / 100)), 0.00) AS net_owner_income
FROM OWNER o
LEFT JOIN PROPERTY p ON o.owner_id = p.owner_id
LEFT JOIN AGENT a ON p.agent_id = a.agent_id
LEFT JOIN LEASE l ON p.property_id = l.property_id AND l.lease_status = 'ACTIVE'
LEFT JOIN RENT_PAYMENT rp ON l.lease_id = rp.lease_id AND rp.payment_status = 'PAID'
LEFT JOIN MAINTENANCE_REQUEST mr ON p.property_id = mr.property_id AND mr.status = 'RESOLVED'
GROUP BY o.owner_id, o.first_name, o.last_name, o.email;

-- View 2: Property Occupancy & Status Summary
DROP VIEW IF EXISTS vw_property_occupancy_summary;
CREATE VIEW vw_property_occupancy_summary AS
SELECT 
    COUNT(*) AS total_properties,
    SUM(CASE WHEN availability_status = 'OCCUPIED' THEN 1 ELSE 0 END) AS occupied_count,
    SUM(CASE WHEN availability_status = 'AVAILABLE' THEN 1 ELSE 0 END) AS available_count,
    SUM(CASE WHEN availability_status = 'UNDER_MAINTENANCE' THEN 1 ELSE 0 END) AS maintenance_count,
    ROUND((SUM(CASE WHEN availability_status = 'OCCUPIED' THEN 1 ELSE 0 END) / COUNT(*)) * 100, 2) AS occupancy_rate_percentage
FROM PROPERTY;

-- View 3: Overdue Payments Tracker (Matches UI '$1,450.00 Overdue')
DROP VIEW IF EXISTS vw_overdue_payments;
CREATE VIEW vw_overdue_payments AS
SELECT 
    rp.payment_id,
    p.property_id,
    p.title AS property_title,
    CONCAT(t.first_name, ' ', t.last_name) AS tenant_name,
    t.phone AS tenant_phone,
    t.email AS tenant_email,
    rp.amount_due,
    rp.due_date,
    DATEDIFF(CURDATE(), rp.due_date) AS days_overdue,
    rp.payment_status
FROM RENT_PAYMENT rp
JOIN LEASE l ON rp.lease_id = l.lease_id
JOIN PROPERTY p ON l.property_id = p.property_id
JOIN TENANT t ON l.primary_tenant_id = t.tenant_id
WHERE rp.payment_status = 'OVERDUE' OR (rp.payment_status = 'PENDING' AND rp.due_date < CURDATE());

-- View 4: Historical Tenancy & Ownership Records
DROP VIEW IF EXISTS vw_lease_history;
CREATE VIEW vw_lease_history AS
SELECT 
    l.lease_id,
    p.property_id,
    p.title AS property_title,
    CONCAT(o.first_name, ' ', o.last_name) AS owner_name,
    CONCAT(t.first_name, ' ', t.last_name) AS tenant_name,
    l.start_date,
    l.end_date,
    l.rent_amount,
    l.lease_status,
    COALESCE(sd.deposit_status, 'N/A') AS deposit_status
FROM LEASE l
JOIN PROPERTY p ON l.property_id = p.property_id
JOIN OWNER o ON p.owner_id = o.owner_id
JOIN TENANT t ON l.primary_tenant_id = t.tenant_id
ORDER BY l.start_date DESC;


-- ----------------------------------------------------------------------------
-- PART B: ADVANCED CHALLENGE TRIGGERS (Preventing Overlapping Leases)
-- ----------------------------------------------------------------------------

DELIMITER $$

-- Trigger 1: Prevent overlapping active leases upon INSERT
DROP TRIGGER IF EXISTS trg_prevent_overlapping_leases_insert$$
CREATE TRIGGER trg_prevent_overlapping_leases_insert
BEFORE INSERT ON LEASE
FOR EACH ROW
BEGIN
    DECLARE overlap_count INT DEFAULT 0;

    -- Only validate when lease is being created in ACTIVE status
    IF NEW.lease_status = 'ACTIVE' THEN
        SELECT COUNT(*) INTO overlap_count
        FROM LEASE
        WHERE property_id = NEW.property_id
          AND lease_status = 'ACTIVE'
          AND (
              -- Standard date-interval intersection test:
              -- (StartA <= EndB) and (EndA >= StartB)
              (NEW.start_date <= end_date AND NEW.end_date >= start_date)
          );

        IF overlap_count > 0 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'INTEGRITY ERROR: Overlapping active lease detected for this property! Two active tenants cannot hold the same unit concurrently.';
        END IF;
    END IF;
END$$

-- Trigger 2: Prevent overlapping active leases upon UPDATE
DROP TRIGGER IF EXISTS trg_prevent_overlapping_leases_update$$
CREATE TRIGGER trg_prevent_overlapping_leases_update
BEFORE UPDATE ON LEASE
FOR EACH ROW
BEGIN
    DECLARE overlap_count INT DEFAULT 0;

    -- Only validate if status is ACTIVE and dates or status changed
    IF NEW.lease_status = 'ACTIVE' THEN
        SELECT COUNT(*) INTO overlap_count
        FROM LEASE
        WHERE property_id = NEW.property_id
          AND lease_id <> OLD.lease_id
          AND lease_status = 'ACTIVE'
          AND (NEW.start_date <= end_date AND NEW.end_date >= start_date);

        IF overlap_count > 0 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'INTEGRITY ERROR: Cannot update lease. Date range conflicts with another active lease on this property.';
        END IF;
    END IF;
END$$

-- Trigger 3: Automatically sync PROPERTY availability to 'OCCUPIED' when active lease created
DROP TRIGGER IF EXISTS trg_lease_after_insert$$
CREATE TRIGGER trg_lease_after_insert
AFTER INSERT ON LEASE
FOR EACH ROW
BEGIN
    IF NEW.lease_status = 'ACTIVE' THEN
        UPDATE PROPERTY
        SET availability_status = 'OCCUPIED'
        WHERE property_id = NEW.property_id;
    END IF;
END$$

-- Trigger 4: Automatically free PROPERTY status to 'AVAILABLE' when lease expires/terminates
DROP TRIGGER IF EXISTS trg_lease_after_update$$
CREATE TRIGGER trg_lease_after_update
AFTER UPDATE ON LEASE
FOR EACH ROW
BEGIN
    DECLARE remaining_active INT DEFAULT 0;
    
    IF NEW.lease_status IN ('EXPIRED', 'TERMINATED') AND OLD.lease_status = 'ACTIVE' THEN
        -- Check if any other active lease exists on this property
        SELECT COUNT(*) INTO remaining_active
        FROM LEASE
        WHERE property_id = NEW.property_id
          AND lease_status = 'ACTIVE';

        IF remaining_active = 0 THEN
            UPDATE PROPERTY
            SET availability_status = 'AVAILABLE'
            WHERE property_id = NEW.property_id;
        END IF;
    END IF;
END$$


-- ----------------------------------------------------------------------------
-- PART C: STORED PROCEDURES & ACID TRANSACTIONS (Syllabus: PL/SQL & Transactions)
-- ----------------------------------------------------------------------------

-- Procedure 1: sp_create_lease_transaction
-- Demonstrates an atomic transaction: Creates lease, assigns party, establishes deposit escrow,
-- generates first month rent bill, and updates property. All or nothing!
DROP PROCEDURE IF EXISTS sp_create_lease_transaction$$
CREATE PROCEDURE sp_create_lease_transaction (
    IN p_property_id INT,
    IN p_tenant_id INT,
    IN p_agent_id INT,
    IN p_start_date DATE,
    IN p_end_date DATE,
    IN p_rent_amount DECIMAL(10,2),
    IN p_deposit_amount DECIMAL(10,2),
    IN p_payment_due_day INT,
    OUT p_out_lease_id INT,
    OUT p_out_status VARCHAR(100)
)
proc_label: BEGIN
    DECLARE v_new_lease_id INT;
    DECLARE v_prop_status VARCHAR(30);

    -- Declare exception handler to ROLLBACK if any error occurs
    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SET p_out_lease_id = 0;
        SET p_out_status = 'FAILED: Transaction rolled back due to SQL error or lease overlap.';
    END;

    -- Validate dates
    IF p_end_date <= p_start_date THEN
        SET p_out_lease_id = 0;
        SET p_out_status = 'FAILED: Lease end date must be strictly after start date.';
        LEAVE proc_label;
    END IF;

    -- Begin Transaction
    START TRANSACTION;

    -- 1. Check property existence & status with row lock
    SELECT availability_status INTO v_prop_status
    FROM PROPERTY
    WHERE property_id = p_property_id
    FOR UPDATE;

    IF v_prop_status = 'UNDER_MAINTENANCE' THEN
        ROLLBACK;
        SET p_out_lease_id = 0;
        SET p_out_status = 'FAILED: Property is currently under maintenance. Cannot lease.';
        LEAVE proc_label;
    END IF;

    -- 2. Insert into LEASE table (Trigger trg_prevent_overlapping_leases_insert will fire)
    INSERT INTO LEASE (
        property_id, primary_tenant_id, agent_id,
        start_date, end_date, rent_amount, deposit_required,
        payment_due_day, lease_status
    ) VALUES (
        p_property_id, p_tenant_id, p_agent_id,
        p_start_date, p_end_date, p_rent_amount, p_deposit_amount,
        p_payment_due_day, 'ACTIVE'
    );

    SET v_new_lease_id = LAST_INSERT_ID();

    -- 3. Register Primary Occupant in LEASE_PARTY
    INSERT INTO LEASE_PARTY (lease_id, tenant_id, party_role, joined_date)
    VALUES (v_new_lease_id, p_tenant_id, 'PRIMARY_TENANT', p_start_date);

    -- 4. Establish Security Deposit Record
    INSERT INTO SECURITY_DEPOSIT (
        lease_id, total_deposit_amount, paid_amount, deposit_status
    ) VALUES (
        v_new_lease_id, p_deposit_amount, 0.00, 'PENDING'
    );

    -- 5. Generate First Month Rent Payment Invoice
    INSERT INTO RENT_PAYMENT (
        lease_id, amount_due, amount_paid, due_date, payment_status, notes
    ) VALUES (
        v_new_lease_id, p_rent_amount, 0.00, p_start_date, 'PENDING', 'Initial Month Rent Due'
    );

    -- 6. Update Property Status to OCCUPIED
    UPDATE PROPERTY
    SET availability_status = 'OCCUPIED'
    WHERE property_id = p_property_id;

    -- Commit transaction
    COMMIT;

    SET p_out_lease_id = v_new_lease_id;
    SET p_out_status = 'SUCCESS: Lease created and synchronized with deposit, party, and rent invoice.';
END$$

-- Procedure 2: sp_record_rent_payment
-- Process rent installment with atomic validation
DROP PROCEDURE IF EXISTS sp_record_rent_payment$$
CREATE PROCEDURE sp_record_rent_payment (
    IN p_payment_id INT,
    IN p_amount_paid DECIMAL(10,2),
    IN p_method VARCHAR(30),
    IN p_txn_ref VARCHAR(100),
    OUT p_result VARCHAR(100)
)
BEGIN
    DECLARE v_due DECIMAL(10,2);
    DECLARE v_already_paid DECIMAL(10,2);
    DECLARE v_new_total DECIMAL(10,2);

    DECLARE EXIT HANDLER FOR SQLEXCEPTION
    BEGIN
        ROLLBACK;
        SET p_result = 'FAILED: Transaction rolled back.';
    END;

    START TRANSACTION;

    SELECT amount_due, amount_paid INTO v_due, v_already_paid
    FROM RENT_PAYMENT
    WHERE payment_id = p_payment_id
    FOR UPDATE;

    SET v_new_total = v_already_paid + p_amount_paid;

    UPDATE RENT_PAYMENT
    SET 
        amount_paid = v_new_total,
        payment_date = CURDATE(),
        payment_method = p_method,
        transaction_reference = p_txn_ref,
        payment_status = CASE 
            WHEN v_new_total >= v_due THEN 'PAID'
            ELSE 'PARTIALLY_PAID'
        END
    WHERE payment_id = p_payment_id;

    COMMIT;
    SET p_result = 'SUCCESS: Payment recorded successfully.';
END$$

-- Function: Check if a property is occupied on a given date
DROP FUNCTION IF EXISTS fn_is_property_occupied$$
CREATE FUNCTION fn_is_property_occupied(p_prop_id INT, p_target_date DATE)
RETURNS BOOLEAN
DETERMINISTIC
READS SQL DATA
BEGIN
    DECLARE v_cnt INT;
    SELECT COUNT(*) INTO v_cnt
    FROM LEASE
    WHERE property_id = p_prop_id
      AND lease_status = 'ACTIVE'
      AND p_target_date BETWEEN start_date AND end_date;
      
    RETURN (v_cnt > 0);
END$$

DELIMITER ;
