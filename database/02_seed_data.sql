-- ============================================================================
-- SEED DATA: REAL ESTATE PROPERTY AND RENTAL MANAGEMENT SYSTEM
-- Populates all tables with authentic Indian names, cities, and properties
-- Project Lead / Submitted by: Sahil Athar
-- ============================================================================

USE real_estate_db;

-- Clean existing data first to prevent duplicates when re-seeding
SET FOREIGN_KEY_CHECKS = 0;
TRUNCATE TABLE PROPERTY_DOCUMENT;
TRUNCATE TABLE INSPECTION;
TRUNCATE TABLE MAINTENANCE_REQUEST;
TRUNCATE TABLE SECURITY_DEPOSIT;
TRUNCATE TABLE RENT_PAYMENT;
TRUNCATE TABLE LEASE_PARTY;
TRUNCATE TABLE LEASE;
TRUNCATE TABLE PROPERTY_LISTING;
TRUNCATE TABLE TENANT;
TRUNCATE TABLE PROPERTY;
TRUNCATE TABLE AGENT;
TRUNCATE TABLE OWNER;
TRUNCATE TABLE PROPERTY_TYPE;
SET FOREIGN_KEY_CHECKS = 1;

-- 1. PROPERTY TYPES
INSERT INTO PROPERTY_TYPE (type_name, description) VALUES
('2BHK / 3BHK Apartment', 'Modern multi-story apartment unit in gated residential community'),
('Luxury Penthouse', 'Top-floor luxury suite with panoramic city skyline terrace'),
('Standalone Villa', 'Independent spacious bungalow with private garden and parking'),
('Commercial Studio', 'Prime urban work-live space suitable for professionals and clinics'),
('Duplex / Townhouse', 'Multi-level connected family home with dedicated amenities');

-- 2. OWNERS (Indian Property Owners)
INSERT INTO OWNER (first_name, last_name, email, phone, tax_id, address, city, state) VALUES
('Ramesh', 'Sharma', 'ramesh.sharma@gmail.com', '+91-98111-22334', 'PAN-ABCPS1234F', '12 Barakhamba Road', 'New Delhi', 'DL'),
('Rajesh', 'Verma', 'rajesh.verma@outlook.com', '+91-98222-33445', 'PAN-BHYPV5678K', '45 Hill Road, Bandra West', 'Mumbai', 'MH'),
('Priya', 'Patel', 'priya.patel@gmail.com', '+91-98333-44556', 'PAN-CKLPP9012M', '78 SG Highway, Bodakdev', 'Ahmedabad', 'GJ'),
('Anita', 'Desai', 'anita.desai@yahoo.com', '+91-98444-55667', 'PAN-DMQPD3456Q', '22 Indiranagar 100ft Road', 'Bengaluru', 'KA');

-- 3. AGENT (Submitted by: Sahil Athar)
INSERT INTO AGENT (first_name, last_name, email, phone, license_number, commission_rate, status) VALUES
('Sahil', 'Athar', 'sahil.athar@propio.in', '+91-98765-43210', 'AG-LIC-IND-2026-01', 5.00, 'ACTIVE');

-- 4. PROPERTIES (Realistic Indian Metro & Tier-1 City Rents)
INSERT INTO PROPERTY (title, type_id, owner_id, agent_id, address_line1, address_line2, city, state, zip_code, square_feet, bedrooms, bathrooms, monthly_rent, security_deposit_amount, availability_status, image_url) VALUES
('Gulmohar Residency Apt 4B', 1, 1, 1, 'Plot 271, Gomti Nagar', 'Phase 2', 'Lucknow', 'UP', '226010', 950, 2, 2.0, 22000.00, 44000.00, 'OCCUPIED', 'https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=600&q=80'),
('Shivalik Luxury Villa', 3, 2, 1, 'Bandra West Promenade', 'Bungalow 25', 'Mumbai', 'MH', '400050', 2850, 4, 3.5, 125000.00, 300000.00, 'OCCUPIED', 'https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=600&q=80'),
('Skyline Heights Penthouse', 2, 1, 1, 'Barakhamba Towers', 'Floor 18', 'New Delhi', 'DL', '110001', 3200, 4, 4.5, 150000.00, 350000.00, 'OCCUPIED', 'https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=600&q=80'),
('Green Valley Lake Villa', 3, 4, 1, 'Whitefield Main Road', 'Villa 12', 'Bengaluru', 'KA', '560066', 3100, 4, 3.0, 68000.00, 150000.00, 'AVAILABLE', 'https://images.unsplash.com/photo-1580587771525-78b9dba3b914?auto=format&fit=crop&w=600&q=80'),
('Cyber City Creator Studio', 4, 3, 1, 'DLF Cyber City Phase 2', 'Tower B', 'Gurugram', 'HR', '122002', 850, 1, 1.0, 42000.00, 84000.00, 'AVAILABLE', 'https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?auto=format&fit=crop&w=600&q=80'),
('Ganga Enclave Family Duplex', 5, 1, 1, 'Sector 62 Institutional Area', 'Block C', 'Noida', 'UP', '201301', 1700, 3, 2.5, 36000.00, 72000.00, 'UNDER_MAINTENANCE', 'https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=600&q=80'),
('Park View Urban Flat', 1, 2, 1, 'Civil Lines Extension', 'Flat 101', 'Jaipur', 'RJ', '302006', 1150, 2, 2.0, 26000.00, 52000.00, 'OCCUPIED', 'https://images.unsplash.com/photo-1522708323590-d24dbb6b0267?auto=format&fit=crop&w=600&q=80'),
('Palm Meadows Apartment', 1, 4, 1, 'Koregaon Park North Main', 'Building A', 'Pune', 'MH', '411001', 1300, 3, 2.0, 38000.00, 76000.00, 'AVAILABLE', 'https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&w=600&q=80');

-- 5. TENANTS (Indian Tenants)
INSERT INTO TENANT (first_name, last_name, email, phone, employment_status, annual_income, emergency_contact, status) VALUES
('Rohan', 'Mehta', 'rohan.mehta@gmail.com', '+91-99111-12345', 'Senior Software Engineer', 1800000.00, 'Sunita Mehta (+91-99111-99887)', 'ACTIVE'),
('Neha', 'Kapoor', 'neha.kapoor@gmail.com', '+91-99222-23456', 'Financial Analyst', 2400000.00, 'Vikram Kapoor (+91-99222-88776)', 'ACTIVE'),
('Amit', 'Verma', 'amit.verma@gmail.com', '+91-99333-34567', 'Product VP', 3200000.00, 'Pooja Verma (+91-99333-77665)', 'ACTIVE'),
('Pooja', 'Singh', 'pooja.singh@gmail.com', '+91-99444-45678', 'Surgeon / Specialist', 2200000.00, 'Dr. Rajendra Singh (+91-99444-66554)', 'ACTIVE'),
('Rahul', 'Malhotra', 'rahul.malhotra@gmail.com', '+91-99555-56789', 'Marketing Director', 2100000.00, 'Kavita Malhotra (+91-99555-55443)', 'ACTIVE'),
('Sneha', 'Gupta', 'sneha.gupta@gmail.com', '+91-99666-67890', 'Data Scientist', 1900000.00, 'Deepak Gupta (+91-99666-44332)', 'PENDING_APPROVAL');

-- 6. PROPERTY LISTINGS
INSERT INTO PROPERTY_LISTING (property_id, agent_id, listing_title, description, listed_rent, listing_status, listing_date, expiry_date) VALUES
(4, 1, 'Prestigious Green Valley Villa in Whitefield', 'Stunning 4 BHK standalone villa with private garden, modular kitchen and two-car covered parking.', 68000.00, 'ACTIVE', '2026-10-01', '2026-12-31'),
(5, 1, 'Chic Cyber City Creator Studio in Gurugram', 'Open concept loft with high ceilings, polished vitrified flooring and fast metro access.', 42000.00, 'ACTIVE', '2026-10-15', '2026-11-30'),
(8, 1, 'Bright Palm Meadows 3BHK in Koregaon Park', 'Spacious master suite, modular fittings, access to community club and swimming pool.', 38000.00, 'ACTIVE', '2026-11-01', '2027-01-31');

-- 7. LEASES
INSERT INTO LEASE (property_id, primary_tenant_id, agent_id, start_date, end_date, rent_amount, deposit_required, payment_due_day, lease_status, renewal_status) VALUES
(1, 1, 1, '2026-01-01', '2026-12-31', 22000.00, 44000.00, 1, 'ACTIVE', 'NONE'),
(2, 2, 1, '2026-02-01', '2027-01-31', 125000.00, 300000.00, 5, 'ACTIVE', 'REQUESTED'),
(3, 3, 1, '2025-06-01', '2026-05-31', 150000.00, 350000.00, 1, 'ACTIVE', 'APPROVED'),
(7, 4, 1, '2025-11-24', '2026-11-24', 26000.00, 52000.00, 1, 'ACTIVE', 'REQUESTED'), -- Expiring today!
(1, 5, 1, '2024-01-01', '2024-12-31', 20000.00, 40000.00, 1, 'EXPIRED', 'NONE');     -- Past tenancy history

-- 8. LEASE PARTIES
INSERT INTO LEASE_PARTY (lease_id, tenant_id, party_role, joined_date) VALUES
(1, 1, 'PRIMARY_TENANT', '2026-01-01'),
(2, 2, 'PRIMARY_TENANT', '2026-02-01'),
(3, 3, 'PRIMARY_TENANT', '2025-06-01'),
(4, 4, 'PRIMARY_TENANT', '2025-11-24'),
(5, 5, 'PRIMARY_TENANT', '2024-01-01');

-- 9. SECURITY DEPOSITS
INSERT INTO SECURITY_DEPOSIT (lease_id, total_deposit_amount, paid_amount, received_date, deposit_status) VALUES
(1, 44000.00, 44000.00, '2026-01-01', 'HELD'),
(2, 300000.00, 300000.00, '2026-02-01', 'HELD'),
(3, 350000.00, 350000.00, '2025-06-01', 'HELD'),
(4, 52000.00, 52000.00, '2025-11-24', 'HELD'),
(5, 40000.00, 40000.00, '2024-01-01', 'REFUNDED');

-- 10. RENT PAYMENTS
INSERT INTO RENT_PAYMENT (lease_id, amount_due, amount_paid, due_date, payment_date, payment_method, payment_status, transaction_reference, notes) VALUES
(1, 22000.00, 22000.00, '2026-09-01', '2026-09-02', 'BANK_TRANSFER', 'PAID', 'NEFT-9021882', 'September rent on time via NEFT'),
(1, 22000.00, 22000.00, '2026-10-01', '2026-10-01', 'UPI', 'PAID', 'UPI-1002931', 'October rent paid via GPay'),
(1, 22000.00, 0.00, '2026-11-01', NULL, NULL, 'OVERDUE', NULL, '3 days grace period elapsed'),
(2, 125000.00, 0.00, '2026-12-05', NULL, NULL, 'PENDING', NULL, 'Scheduled auto-debit on 5th'),
(3, 150000.00, 150000.00, '2026-10-01', '2026-10-01', 'BANK_TRANSFER', 'PAID', 'RTGS-7738291', 'RTGS transfer received'),
(3, 150000.00, 150000.00, '2026-11-01', '2026-10-31', 'BANK_TRANSFER', 'PAID', 'RTGS-8819203', 'RTGS transfer received early'),
(4, 26000.00, 26000.00, '2026-10-01', '2026-10-02', 'UPI', 'PAID', 'UPI-4491022', 'Final month rent cleared via PhonePe');

-- 11. MAINTENANCE REQUESTS
INSERT INTO MAINTENANCE_REQUEST (property_id, tenant_id, issue_title, description, priority, status, estimated_cost, actual_cost, request_date, resolved_date) VALUES
(1, 1, 'Bathroom Pipe Water Seepage', 'Under sink leak observed in main bathroom vanity. Gasket replaced.', 'MEDIUM', 'RESOLVED', 250.00, 220.00, '2026-10-10 09:30:00', '2026-10-11 14:00:00'),
(2, 2, 'Inverter Battery & Wiring Recalibration', 'Routine seasonal inverter battery maintenance and wiring audit.', 'LOW', 'RESOLVED', 180.00, 175.00, '2026-10-18 11:15:00', '2026-10-19 16:45:00'),
(6, 2, 'Balcony Waterproofing Touchup', 'Minor caulking deterioration on second floor balcony deck.', 'MEDIUM', 'IN_PROGRESS', 650.00, 0.00, '2026-11-15 13:00:00', NULL),
(3, 3, 'Smart Lock Battery Sensor Issue', 'Main door biometric lock low battery alert and sensor latency.', 'HIGH', 'REPORTED', 300.00, 0.00, '2026-11-22 18:20:00', NULL);

-- 12. INSPECTIONS
INSERT INTO INSPECTION (property_id, agent_id, inspection_type, inspection_date, inspector_name, overall_condition, notes, followup_required) VALUES
(1, 1, 'MOVE_IN', '2025-12-28', 'Sahil Athar', 'EXCELLENT', 'Fresh paint applied. All fittings operational. Keys handed over.', FALSE),
(2, 1, 'ROUTINE', '2026-08-15', 'Sahil Athar', 'GOOD', 'Property well maintained by tenant. Small garden pruning advised.', FALSE),
(4, 1, 'MOVE_OUT', '2026-09-30', 'Sahil Athar', 'GOOD', 'Prior tenant moved out. Deep cleaning completed. Property ready for new tenant.', FALSE);

-- 13. PROPERTY DOCUMENTS
INSERT INTO PROPERTY_DOCUMENT (property_id, document_name, document_type, file_path, expiry_date) VALUES
(1, 'Title_Deed_Gulmohar_Lucknow.pdf', 'TITLE_DEED', '/uploads/docs/deed_lucknow.pdf', NULL),
(1, 'Building_Fire_Insurance_2026.pdf', 'INSURANCE_POLICY', '/uploads/docs/ins_lucknow_2026.pdf', '2027-01-15'),
(2, 'Lease_Agreement_Bandra_Villa.pdf', 'LEASE_AGREEMENT', '/uploads/docs/lease_bandra_2026.pdf', '2027-01-31'),
(3, 'Penthouse_Structural_Floorplan.pdf', 'FLOOR_PLAN', '/uploads/docs/floorplan_delhi.pdf', NULL);
