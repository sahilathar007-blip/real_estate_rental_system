# Comprehensive Project Report: Real Estate Property and Rental Management System

**Course:** Database Management Systems (DBMS Lab Mini-Project & Internal Exam)  
**Project Title:** Real Estate Property and Rental Management System (Propio)  
**Submitted by:** Sahil Athar (Project Lead & Developer)  
**Primary Database Engine:** MySQL 8.0 / InnoDB Engine  
**Frontend & Backend:** Python Flask, TailwindCSS, Chart.js  

---

## 1. Abstract & Objective
The objective of this database engineering project is to design, implement, and evaluate an enterprise-grade relational database management system that manages property listings, owners, real estate agents, tenants, rental agreements (leases), property inspections, maintenance requests, security deposits, and recurring rent payments.

The system addresses the core academic and industrial challenge of rental operations: **ensuring ACID consistency across multi-table states while guaranteeing that no two tenants receive overlapping active leases for the same property unit**.

---

## 2. Relational Schema Architecture (Suggested Tables)
The database contains **13 strongly-typed tables** in Third Normal Form (3NF/BCNF):

| # | Table Name | Primary Key | Key Foreign Keys | Purpose |
|---|---|---|---|---|
| 1 | `PROPERTY_TYPE` | `type_id` | - | Lookup categories (Apartment, Villa, Studio, Penthouse, Duplex). |
| 2 | `OWNER` | `owner_id` | - | Property owners with tax ID, contact, and billing details. |
| 3 | `AGENT` | `agent_id` | - | Real estate managers, license numbers, and commission percentages. |
| 4 | `PROPERTY` | `property_id` | `type_id`, `owner_id`, `agent_id` | Core asset inventory: address, bedrooms, bathrooms, rent, availability. |
| 5 | `TENANT` | `tenant_id` | - | Tenant applicant profiles, employment info, emergency contacts. |
| 6 | `PROPERTY_LISTING` | `listing_id` | `property_id`, `agent_id` | Public listing catalog with listed rent and validity period. |
| 7 | `LEASE` | `lease_id` | `property_id`, `primary_tenant_id`, `agent_id` | Legally binding rental agreements with start/end dates and rent amount. |
| 8 | `LEASE_PARTY` | `lease_party_id` | `lease_id`, `tenant_id` | M:N association for co-signers, occupants, and guarantors. |
| 9 | `RENT_PAYMENT` | `payment_id` | `lease_id` | Installment invoices: due dates, paid amounts, payment methods, status. |
| 10 | `SECURITY_DEPOSIT` | `deposit_id` | `lease_id` (UNIQUE) | 1:1 escrow tracking of initial deposits, deductions, and refunds. |
| 11 | `MAINTENANCE_REQUEST` | `request_id` | `property_id`, `tenant_id` | Work orders, priority levels (Emergency/High), estimated vs actual cost. |
| 12 | `INSPECTION` | `inspection_id` | `property_id`, `agent_id` | Move-in, move-out, and periodic condition audit logs. |
| 13 | `PROPERTY_DOCUMENT` | `document_id` | `property_id` | Digital archival for deeds, insurance policies, and lease agreements. |

---

## 3. Database Design & Normalization Analysis

### First Normal Form (1NF)
- All attribute values are atomic (e.g., separate columns for `first_name`, `last_name`, `address_line1`, `city`, `state`, `zip_code`).
- No repeating groups or multivalued attributes; co-tenants and multiple occupants are factored into the child table `LEASE_PARTY`.

### Second Normal Form (2NF)
- The schema is in 1NF and every non-prime attribute is fully functionally dependent on the entire primary key (surrogate single-column primary keys used across all tables).
- No partial key dependencies exist.

### Third Normal Form (3NF) & Boyce-Codd Normal Form (BCNF)
- No transitive dependencies exist. For example, property type description is not stored inside `PROPERTY`; it is normalized into `PROPERTY_TYPE`.
- Owner personal details are isolated in `OWNER`, ensuring non-key attributes depend only on the primary key.

---

## 4. Advanced Challenge Solution: Overlapping Lease Prevention & Consistency

### The Business Rule
A property unit can only be occupied by one active lease at any given calendar point. If a lease is currently active from `2026-01-01` to `2026-12-31`, no second lease can be scheduled whose period intersects with this range.

### Mathematical Overlap Test
Two date intervals `[StartA, EndA]` and `[StartB, EndB]` overlap if and only if:
$$\text{StartA} \le \text{EndB} \quad \text{AND} \quad \text{EndA} \ge \text{StartB}$$

### MySQL Trigger Implementation
```sql
CREATE TRIGGER trg_prevent_overlapping_leases_insert
BEFORE INSERT ON LEASE
FOR EACH ROW
BEGIN
    DECLARE overlap_count INT DEFAULT 0;

    IF NEW.lease_status = 'ACTIVE' THEN
        SELECT COUNT(*) INTO overlap_count
        FROM LEASE
        WHERE property_id = NEW.property_id
          AND lease_status = 'ACTIVE'
          AND (NEW.start_date <= end_date AND NEW.end_date >= start_date);

        IF overlap_count > 0 THEN
            SIGNAL SQLSTATE '45000'
            SET MESSAGE_TEXT = 'INTEGRITY ERROR: Overlapping active lease detected for this property!';
        END IF;
    END IF;
END;
```

### Stored Procedure with ACID Transaction (`sp_create_lease_transaction`)
```sql
START TRANSACTION;
  -- Lock row to prevent race conditions
  SELECT availability_status FROM PROPERTY WHERE property_id = p_property_id FOR UPDATE;
  
  -- Insert Lease (fires BEFORE INSERT trigger)
  INSERT INTO LEASE (...) VALUES (...);
  
  -- Sync party, deposit, and initial rent invoice
  INSERT INTO LEASE_PARTY (...) VALUES (...);
  INSERT INTO SECURITY_DEPOSIT (...) VALUES (...);
  INSERT INTO RENT_PAYMENT (...) VALUES (...);
  
  -- Update unit state
  UPDATE PROPERTY SET availability_status = 'OCCUPIED' WHERE property_id = p_property_id;
COMMIT;
```

---

## 5. Primary Syllabus Coverage Summary

1. **Relationships**: 1:1 (`LEASE` to `SECURITY_DEPOSIT`), 1:N (`OWNER` to `PROPERTY`, `PROPERTY` to `LEASE`), M:N (`LEASE` to `TENANT` via `LEASE_PARTY`).
2. **Constraints**: `PRIMARY KEY`, `FOREIGN KEY` with `ON DELETE CASCADE` / `RESTRICT`, `CHECK (monthly_rent > 0)`, `CHECK (end_date > start_date)`, `UNIQUE (email)`.
3. **Date Functions**: `CURDATE()`, `NOW()`, `DATEDIFF(end_date, CURDATE())`, `DATE_ADD(CURDATE(), INTERVAL 30 DAY)`, `DATE_FORMAT(payment_date, '%Y-%m')`.
4. **PL/SQL & Procedural SQL**: Triggers (`trg_prevent_overlapping_leases`), Stored Procedures (`sp_create_lease_transaction`, `sp_record_rent_payment`), Functions (`fn_is_property_occupied`).
5. **Transactions**: `START TRANSACTION`, `COMMIT`, `ROLLBACK`, `SAVEPOINT`, row-level locking (`FOR UPDATE`).
6. **Reporting Views**: `vw_owner_income_report`, `vw_property_occupancy_summary`, `vw_overdue_payments`.

---

## 6. Top 10 Viva Voce Questions & Model Answers for Internal Exam

#### Q1: What is the purpose of foreign key constraints, and why did you use `ON DELETE RESTRICT` on `OWNER`?
**Answer:** Foreign keys enforce referential integrity between parent and child tables. We used `ON DELETE RESTRICT` on `OWNER` so that an owner record cannot be deleted accidentally while active properties are tied to them, preventing orphan property records.

#### Q2: How does your trigger prevent two tenants from receiving overlapping active leases?
**Answer:** The `BEFORE INSERT` trigger tests the date collision condition: `(NEW.start_date <= end_date AND NEW.end_date >= start_date)` where `lease_status = 'ACTIVE'`. If `COUNT(*) > 0`, it invokes `SIGNAL SQLSTATE '45000'`, which aborts the SQL execution and raises a custom error message.

#### Q3: What is the difference between `WHERE` and `HAVING` in your revenue report query?
**Answer:** `WHERE` filters rows *before* aggregation occurs (e.g., filtering `payment_status = 'PAID'`). `HAVING` filters aggregated groups *after* `GROUP BY` has evaluated (e.g., `HAVING SUM(rp.amount_paid) > 2000`).

#### Q4: Why did you use `DECIMAL(10,2)` instead of `FLOAT` or `DOUBLE` for rent and deposit amounts?
**Answer:** `FLOAT` and `DOUBLE` use binary floating-point representation, which causes rounding inaccuracies. `DECIMAL` stores exact fixed-point numerical values, mandatory for financial transactions and audit compliance.

#### Q5: What is `SIGNAL SQLSTATE '45000'` in MySQL?
**Answer:** `SQLSTATE '45000'` is the standard ANSI SQL code representing an unhandled user-defined exception. It instructs the database engine to rollback and return a custom error message.

#### Q6: Explain what ACID properties mean in your `sp_create_lease_transaction` procedure.
**Answer:**
- **Atomicity:** All 4 steps (create lease, link occupant, open deposit, create rent bill) either succeed completely or rollback together.
- **Consistency:** Triggers and foreign key constraints are strictly preserved.
- **Isolation:** Row-locking with `FOR UPDATE` prevents race conditions.
- **Durability:** Once committed, records persist in InnoDB transaction redo logs.

#### Q7: Why did you create an index on `(property_id, start_date, end_date, lease_status)`?
**Answer:** It is a composite index that covers the exact lookup condition performed by our overlap detection trigger and search filters, converting costly full table scans into efficient $O(\log N)$ B-Tree index range scans.

#### Q8: What is a Database View, and why did you use `vw_owner_income_report`?
**Answer:** A view is a virtual table defined by a stored query. It abstracts complex multi-table joins and calculations (rent collected minus maintenance and agent fees), offering secure, simplified reporting for accountants without recalculating formulas manually.

#### Q9: How do you handle rent installments that are partially paid?
**Answer:** In `RENT_PAYMENT`, `amount_due` and `amount_paid` are recorded separately. Our stored procedure `sp_record_rent_payment` checks `IF amount_paid >= amount_due THEN 'PAID' ELSE 'PARTIALLY_PAID'`, keeping payment states mathematically consistent.

#### Q10: How does the web dashboard communicate with your database?
**Answer:** The Flask web app communicates natively via `pymysql` executing parameterized SQL queries to prevent SQL Injection attacks. It also includes an automatic fallback simulation engine so it can run even if MySQL service port 3306 is temporarily stopped.
