# Real Estate Property and Rental Management System (Propio)

**Internal Examination / DBMS Mini-Project Submission**  
**Team Members:** Sahil Athar, Mohd Tashab Ali, Akash Kumar, Harshvardhan Chaudhary, TCA2573016  
**Primary Syllabus Coverage:** Database Design, Relationships (FKs), Constraints, Date Functions, PL/SQL (Triggers, Stored Procedures, Functions, Views), ACID Transactions, Indexes, and Analytical Reporting.

---

## 🚀 Quick Start Guide (Windows)

### Option 1: One-Click Launch (Instant Demo)
1. Double-click `run.bat` in this folder, or open terminal and run:
   ```powershell
   python app.py
   ```
2. Open your web browser and go to:
   👉 **`http://127.0.0.1:5000`**
3. The dashboard will launch immediately with full interactive data!

---

### Option 2: Connect to Live MySQL 8.0 Server

#### Step 1: Start MySQL
Ensure your MySQL Server is running:
- **If using MySQL Server 8.0**: Open Windows Start Menu -> type `Services` -> find **MySQL80** -> right click **Start**. (Or run `net start MySQL80` in admin command prompt).
- **If using XAMPP / WampServer**: Open XAMPP Control Panel -> click **Start** next to MySQL.

#### Step 2: Initialize Database and Tables
Run our automated setup script:
```powershell
python setup_database.py --user root --password your_password
```
*(If your MySQL root user has no password, leave out the `--password` flag or pass `""`).*

The script automatically:
1. Creates the database `real_estate_db`.
2. Executes `database/01_schema.sql` (13 relational tables, PKs, FKs, CHECK constraints).
3. Executes `database/02_seed_data.sql` (Populates realistic listings, leases, tenants, overdue payments).
4. Executes `database/03_advanced_challenges.sql` (Installs overlapping lease prevention triggers, views, and ACID stored procedures).
5. Prints a table verification report.

#### Step 3: Run the Web Dashboard
```powershell
python app.py
```
Visit `http://127.0.0.1:5000`. You will see the green indicator: `🟢 MySQL 8.0 Connected`.

---

## 📂 Project Directory Structure

```text
real_estate_rental_system/
├── database/
│   ├── 01_schema.sql                  <- All 13 tables, primary keys, foreign keys, CHECK constraints, indexes
│   ├── 02_seed_data.sql               <- Realistic sample data matching the dashboard mockup
│   ├── 03_advanced_challenges.sql     <- Overlapping lease triggers, ACID transaction stored procedures, views
│   └── 04_exam_queries_and_viva.sql   <- Syllabus viva queries: Joins, Date math, Aggregations, Window functions
├── templates/
│   ├── base.html                      <- Common layout with sidebar, navbar, and MySQL connection manager
│   ├── index.html                     <- Propio Modern Dashboard matching your uploaded mockup
│   ├── properties.html                <- Property catalog, filters, and "+ Add Property" modal
│   ├── leases.html                    <- Lease agreements & Advanced Overlap Integrity Demo
│   ├── payments.html                  <- Rent payments, overdue invoices, and security deposits
│   ├── maintenance.html               <- Maintenance work orders and inspection records
│   └── sql_runner.html                <- Interactive SQL console for viva live demonstration
├── static/
│   └── css/styles.css                 <- Polished styles and custom fonts
├── app.py                             <- Flask backend routes, REST APIs, and database dispatcher
├── db_config.py                       <- MySQL / Dual-mode connection manager
├── setup_database.py                  <- Automated database initializer CLI
├── requirements.txt                   <- Python dependencies (flask, pymysql)
├── run.bat                            <- Windows 1-click startup script
├── PROJECT_REPORT.md                  <- Full college exam report, ER model, normalization, and viva answers
└── README.md                          <- This guide
```

---

## 💡 Where to Put Your Code or Queries

### Where to paste the SQL queries in MySQL Workbench / phpMyAdmin:
1. Open **MySQL Workbench** (or `http://localhost/phpmyadmin` in XAMPP).
2. Connect to your Local instance.
3. Open a New SQL Tab (`Ctrl + T`).
4. Copy and paste the contents of:
   - First: `database/01_schema.sql` -> click **Execute** (lightning icon).
   - Second: `database/02_seed_data.sql` -> click **Execute**.
   - Third: `database/03_advanced_challenges.sql` -> click **Execute**.
5. To test specific exam queries during viva, open `database/04_exam_queries_and_viva.sql` or use the built-in **SQL Viva Runner** tab in the web application!

---

## 🎯 How the Advanced Challenge Works

**Requirement from Exam Sheet:**  
> *"Prevent two tenants from receiving overlapping active leases for the same property while ensuring that deposits, rent payments, and lease status updates remain consistent."*

### 1. Database-Level Trigger Enforcement (`trg_prevent_overlapping_leases_insert`)
When an `INSERT` or `UPDATE` happens on `LEASE`:
```sql
SELECT COUNT(*) INTO overlap_count
FROM LEASE
WHERE property_id = NEW.property_id
  AND lease_status = 'ACTIVE'
  AND (NEW.start_date <= end_date AND NEW.end_date >= start_date);

IF overlap_count > 0 THEN
    SIGNAL SQLSTATE '45000'
    SET MESSAGE_TEXT = 'INTEGRITY ERROR: Overlapping active lease detected for this property!';
END IF;
```
If an overlap exists, MySQL raises error code `45000` and halts the transaction.

### 2. ACID Transactional Stored Procedure (`sp_create_lease_transaction`)
Executes inside `START TRANSACTION;` with `DECLARE EXIT HANDLER FOR SQLEXCEPTION`:
1. Row-locks the target property with `SELECT ... FOR UPDATE`.
2. Inserts lease.
3. Registers primary occupant in `LEASE_PARTY`.
4. Creates initial `SECURITY_DEPOSIT` escrow record.
5. Issues first month's `RENT_PAYMENT` bill.
6. Updates `PROPERTY.availability_status = 'OCCUPIED'`.
7. `COMMIT` (or `ROLLBACK` on collision).
