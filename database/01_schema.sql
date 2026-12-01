-- ============================================================================
-- DATABASE SCHEMA: REAL ESTATE PROPERTY AND RENTAL MANAGEMENT SYSTEM
-- Target Database: MySQL 8.0+
-- Project: DBMS Internal Examination / Mini-Project
-- Submitted by: Sahil Athar (Project Lead & Developer)
-- Description: Complete Relational Schema covering 13 tables:
--              Properties, Owners, Agents, Tenants, Listings, Leases,
--              Lease Parties, Rent Payments, Security Deposits,
--              Maintenance Requests, Property Inspections, and Documents.
-- ============================================================================

CREATE DATABASE IF NOT EXISTS real_estate_db;
USE real_estate_db;

-- ----------------------------------------------------------------------------
-- SAFE TABLE CLEANUP (Reverse Dependency Order)
-- ----------------------------------------------------------------------------
SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS PROPERTY_DOCUMENT;
DROP TABLE IF EXISTS INSPECTION;
DROP TABLE IF EXISTS MAINTENANCE_REQUEST;
DROP TABLE IF EXISTS SECURITY_DEPOSIT;
DROP TABLE IF EXISTS RENT_PAYMENT;
DROP TABLE IF EXISTS LEASE_PARTY;
DROP TABLE IF EXISTS LEASE;
DROP TABLE IF EXISTS PROPERTY_LISTING;
DROP TABLE IF EXISTS TENANT;
DROP TABLE IF EXISTS PROPERTY;
DROP TABLE IF EXISTS AGENT;
DROP TABLE IF EXISTS OWNER;
DROP TABLE IF EXISTS PROPERTY_TYPE;
SET FOREIGN_KEY_CHECKS = 1;

-- ----------------------------------------------------------------------------
-- 1. PROPERTY_TYPE TABLE (Lookup Category for Real Estate Assets)
-- ----------------------------------------------------------------------------
CREATE TABLE PROPERTY_TYPE (
    type_id INT AUTO_INCREMENT PRIMARY KEY,
    type_name VARCHAR(50) NOT NULL UNIQUE,
    description VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 2. OWNER TABLE (Property Owners & Landlords)
-- ----------------------------------------------------------------------------
CREATE TABLE OWNER (
    owner_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    tax_id VARCHAR(50) UNIQUE, -- PAN / Aadhaar / National Tax ID
    address VARCHAR(255) NOT NULL,
    city VARCHAR(50) NOT NULL,
    state VARCHAR(50) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 3. AGENT TABLE (Real Estate Agents / Property Managers)
-- ----------------------------------------------------------------------------
CREATE TABLE AGENT (
    agent_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    license_number VARCHAR(50) NOT NULL UNIQUE,
    commission_rate DECIMAL(5,2) NOT NULL DEFAULT 5.00 CHECK (commission_rate >= 0.00 AND commission_rate <= 100.00),
    status ENUM('ACTIVE', 'INACTIVE') DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 4. PROPERTY TABLE (Core Real Estate Inventory)
-- ----------------------------------------------------------------------------
CREATE TABLE PROPERTY (
    property_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(150) NOT NULL,
    type_id INT NOT NULL,
    owner_id INT NOT NULL,
    agent_id INT NULL,
    address_line1 VARCHAR(150) NOT NULL,
    address_line2 VARCHAR(100),
    city VARCHAR(60) NOT NULL,
    state VARCHAR(50) NOT NULL,
    zip_code VARCHAR(20) NOT NULL,
    square_feet INT NOT NULL CHECK (square_feet > 0),
    bedrooms INT NOT NULL DEFAULT 1 CHECK (bedrooms >= 0),
    bathrooms DECIMAL(3,1) NOT NULL DEFAULT 1.0 CHECK (bathrooms >= 0.0),
    monthly_rent DECIMAL(10,2) NOT NULL CHECK (monthly_rent > 0.00),
    security_deposit_amount DECIMAL(10,2) NOT NULL CHECK (security_deposit_amount >= 0.00),
    availability_status ENUM('AVAILABLE', 'OCCUPIED', 'UNDER_MAINTENANCE', 'RESERVED') DEFAULT 'AVAILABLE',
    image_url VARCHAR(255) DEFAULT 'https://images.unsplash.com/photo-1560518883-ce09059eeffa?auto=format&fit=crop&w=600&q=80',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_property_type FOREIGN KEY (type_id) REFERENCES PROPERTY_TYPE(type_id) ON UPDATE CASCADE,
    CONSTRAINT fk_property_owner FOREIGN KEY (owner_id) REFERENCES OWNER(owner_id) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_property_agent FOREIGN KEY (agent_id) REFERENCES AGENT(agent_id) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 5. TENANT TABLE (Tenants & Rental Applicants)
-- ----------------------------------------------------------------------------
CREATE TABLE TENANT (
    tenant_id INT AUTO_INCREMENT PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email VARCHAR(100) NOT NULL UNIQUE,
    phone VARCHAR(20) NOT NULL,
    employment_status VARCHAR(60) DEFAULT 'Employed',
    annual_income DECIMAL(12,2) DEFAULT 0.00 CHECK (annual_income >= 0.00),
    emergency_contact VARCHAR(100),
    status ENUM('ACTIVE', 'INACTIVE', 'PENDING_APPROVAL') DEFAULT 'ACTIVE',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 6. PROPERTY_LISTING TABLE (Marketplace Ads / Public Listings)
-- ----------------------------------------------------------------------------
CREATE TABLE PROPERTY_LISTING (
    listing_id INT AUTO_INCREMENT PRIMARY KEY,
    property_id INT NOT NULL,
    agent_id INT NOT NULL,
    listing_title VARCHAR(200) NOT NULL,
    description TEXT,
    listed_rent DECIMAL(10,2) NOT NULL CHECK (listed_rent > 0.00),
    listing_status ENUM('ACTIVE', 'PENDING', 'CLOSED', 'EXPIRED') DEFAULT 'ACTIVE',
    listing_date DATE NOT NULL,
    expiry_date DATE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_listing_property FOREIGN KEY (property_id) REFERENCES PROPERTY(property_id) ON DELETE CASCADE,
    CONSTRAINT fk_listing_agent FOREIGN KEY (agent_id) REFERENCES AGENT(agent_id) ON UPDATE CASCADE
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 7. LEASE TABLE (Rental Agreements)
-- ----------------------------------------------------------------------------
CREATE TABLE LEASE (
    lease_id INT AUTO_INCREMENT PRIMARY KEY,
    property_id INT NOT NULL,
    primary_tenant_id INT NOT NULL,
    agent_id INT NULL,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    rent_amount DECIMAL(10,2) NOT NULL CHECK (rent_amount > 0.00),
    deposit_required DECIMAL(10,2) NOT NULL CHECK (deposit_required >= 0.00),
    payment_due_day INT NOT NULL DEFAULT 1 CHECK (payment_due_day BETWEEN 1 AND 28),
    lease_status ENUM('ACTIVE', 'PENDING', 'EXPIRED', 'TERMINATED') DEFAULT 'ACTIVE',
    renewal_status ENUM('NONE', 'REQUESTED', 'APPROVED', 'RENEWED') DEFAULT 'NONE',
    termination_date DATE NULL,
    termination_reason VARCHAR(255) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT chk_lease_dates CHECK (end_date > start_date),
    CONSTRAINT fk_lease_property FOREIGN KEY (property_id) REFERENCES PROPERTY(property_id) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_lease_tenant FOREIGN KEY (primary_tenant_id) REFERENCES TENANT(tenant_id) ON DELETE RESTRICT ON UPDATE CASCADE,
    CONSTRAINT fk_lease_agent FOREIGN KEY (agent_id) REFERENCES AGENT(agent_id) ON DELETE SET NULL ON UPDATE CASCADE
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 8. LEASE_PARTY TABLE (Associative Entity for Co-Tenants / Guarantors)
-- ----------------------------------------------------------------------------
CREATE TABLE LEASE_PARTY (
    lease_party_id INT AUTO_INCREMENT PRIMARY KEY,
    lease_id INT NOT NULL,
    tenant_id INT NOT NULL,
    party_role ENUM('PRIMARY_TENANT', 'CO_SIGNER', 'OCCUPANT', 'GUARANTOR') DEFAULT 'OCCUPANT',
    joined_date DATE NOT NULL,
    CONSTRAINT uq_lease_tenant UNIQUE (lease_id, tenant_id),
    CONSTRAINT fk_party_lease FOREIGN KEY (lease_id) REFERENCES LEASE(lease_id) ON DELETE CASCADE,
    CONSTRAINT fk_party_tenant FOREIGN KEY (tenant_id) REFERENCES TENANT(tenant_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 9. RENT_PAYMENT TABLE (Rent Installments, UPI, Net Banking & Invoices)
-- ----------------------------------------------------------------------------
CREATE TABLE RENT_PAYMENT (
    payment_id INT AUTO_INCREMENT PRIMARY KEY,
    lease_id INT NOT NULL,
    amount_due DECIMAL(10,2) NOT NULL CHECK (amount_due >= 0.00),
    amount_paid DECIMAL(10,2) NOT NULL DEFAULT 0.00 CHECK (amount_paid >= 0.00),
    due_date DATE NOT NULL,
    payment_date DATE NULL,
    payment_method ENUM('UPI', 'BANK_TRANSFER', 'CREDIT_CARD', 'DEBIT_CARD', 'CHEQUE', 'CASH') NULL,
    payment_status ENUM('PAID', 'PENDING', 'OVERDUE', 'PARTIALLY_PAID') DEFAULT 'PENDING',
    transaction_reference VARCHAR(100) NULL,
    notes VARCHAR(255) NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_payment_lease FOREIGN KEY (lease_id) REFERENCES LEASE(lease_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 10. SECURITY_DEPOSIT TABLE (Escrow Deposit, Deductions & Refunds)
-- ----------------------------------------------------------------------------
CREATE TABLE SECURITY_DEPOSIT (
    deposit_id INT AUTO_INCREMENT PRIMARY KEY,
    lease_id INT NOT NULL UNIQUE,
    total_deposit_amount DECIMAL(10,2) NOT NULL CHECK (total_deposit_amount >= 0.00),
    paid_amount DECIMAL(10,2) NOT NULL DEFAULT 0.00 CHECK (paid_amount >= 0.00),
    received_date DATE NULL,
    refund_amount DECIMAL(10,2) DEFAULT 0.00 CHECK (refund_amount >= 0.00),
    refund_date DATE NULL,
    deductions DECIMAL(10,2) DEFAULT 0.00 CHECK (deductions >= 0.00),
    deduction_reason VARCHAR(255) NULL,
    deposit_status ENUM('HELD', 'PENDING', 'REFUNDED', 'PARTIALLY_REFUNDED', 'FORFEITED') DEFAULT 'PENDING',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_deposit_lease FOREIGN KEY (lease_id) REFERENCES LEASE(lease_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 11. MAINTENANCE_REQUEST TABLE (Repair Work Orders & Cost Tracking)
-- ----------------------------------------------------------------------------
CREATE TABLE MAINTENANCE_REQUEST (
    request_id INT AUTO_INCREMENT PRIMARY KEY,
    property_id INT NOT NULL,
    tenant_id INT NOT NULL,
    issue_title VARCHAR(150) NOT NULL,
    description TEXT NOT NULL,
    priority ENUM('LOW', 'MEDIUM', 'HIGH', 'EMERGENCY') DEFAULT 'MEDIUM',
    status ENUM('REPORTED', 'IN_PROGRESS', 'RESOLVED', 'CANCELLED') DEFAULT 'REPORTED',
    estimated_cost DECIMAL(10,2) DEFAULT 0.00 CHECK (estimated_cost >= 0.00),
    actual_cost DECIMAL(10,2) DEFAULT 0.00 CHECK (actual_cost >= 0.00),
    request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved_date DATETIME NULL,
    CONSTRAINT fk_maint_property FOREIGN KEY (property_id) REFERENCES PROPERTY(property_id) ON DELETE CASCADE,
    CONSTRAINT fk_maint_tenant FOREIGN KEY (tenant_id) REFERENCES TENANT(tenant_id) ON DELETE RESTRICT
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 12. INSPECTION TABLE (Move-in, Move-out & Routine Condition Audits)
-- ----------------------------------------------------------------------------
CREATE TABLE INSPECTION (
    inspection_id INT AUTO_INCREMENT PRIMARY KEY,
    property_id INT NOT NULL,
    agent_id INT NULL,
    inspection_type ENUM('MOVE_IN', 'MOVE_OUT', 'ROUTINE', 'EMERGENCY') NOT NULL,
    inspection_date DATE NOT NULL,
    inspector_name VARCHAR(100) NOT NULL,
    overall_condition ENUM('EXCELLENT', 'GOOD', 'FAIR', 'POOR') DEFAULT 'GOOD',
    notes TEXT,
    followup_required BOOLEAN DEFAULT FALSE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_inspection_property FOREIGN KEY (property_id) REFERENCES PROPERTY(property_id) ON DELETE CASCADE,
    CONSTRAINT fk_inspection_agent FOREIGN KEY (agent_id) REFERENCES AGENT(agent_id) ON DELETE SET NULL
) ENGINE=InnoDB;

-- ----------------------------------------------------------------------------
-- 13. PROPERTY_DOCUMENT TABLE (Title Deeds, Agreements, Insurance Policies)
-- ----------------------------------------------------------------------------
CREATE TABLE PROPERTY_DOCUMENT (
    document_id INT AUTO_INCREMENT PRIMARY KEY,
    property_id INT NOT NULL,
    document_name VARCHAR(150) NOT NULL,
    document_type ENUM('TITLE_DEED', 'INSURANCE_POLICY', 'TAX_RECEIPT', 'FLOOR_PLAN', 'LEASE_AGREEMENT', 'INSPECTION_REPORT') NOT NULL,
    file_path VARCHAR(255) NOT NULL,
    upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expiry_date DATE NULL,
    CONSTRAINT fk_doc_property FOREIGN KEY (property_id) REFERENCES PROPERTY(property_id) ON DELETE CASCADE
) ENGINE=InnoDB;

-- ============================================================================
-- PERFORMANCE B-TREE INDEXES (Optimizing High-Frequency Searches & Joins)
-- ============================================================================
CREATE INDEX idx_property_availability ON PROPERTY(availability_status, city);
CREATE INDEX idx_lease_dates ON LEASE(property_id, start_date, end_date, lease_status);
CREATE INDEX idx_payment_status ON RENT_PAYMENT(payment_status, due_date);
CREATE INDEX idx_maint_status ON MAINTENANCE_REQUEST(property_id, status);
CREATE INDEX idx_tenant_email ON TENANT(email);
