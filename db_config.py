import os
import pymysql
import sqlite3
from typing import Dict, Any, List, Optional, Tuple

# Default MySQL connection configurations
MYSQL_HOST = os.getenv("MYSQL_HOST", "127.0.0.1")
MYSQL_PORT = int(os.getenv("MYSQL_PORT", 3306))
MYSQL_USER = os.getenv("MYSQL_USER", "root")
MYSQL_PASSWORD = os.getenv("MYSQL_PASSWORD", "")
MYSQL_DB = os.getenv("MYSQL_DB", "real_estate_db")

SQLITE_FALLBACK_PATH = os.path.join(os.path.dirname(__file__), "fallback_demo.db")

class DatabaseManager:
    def __init__(self):
        self.host = MYSQL_HOST
        self.port = MYSQL_PORT
        self.user = MYSQL_USER
        self.password = MYSQL_PASSWORD
        self.database = MYSQL_DB
        self.mode = "CHECKING"
        self.mysql_error = None
        self.check_connection()

    def set_config(self, host, port, user, password, database):
        self.host = host
        self.port = int(port)
        self.user = user
        self.password = password
        self.database = database
        return self.check_connection()

    def check_connection(self) -> bool:
        """Check if MySQL is reachable and initialized."""
        try:
            conn = pymysql.connect(
                host=self.host,
                port=self.port,
                user=self.user,
                password=self.password,
                database=self.database,
                charset='utf8mb4',
                cursorclass=pymysql.cursors.DictCursor,
                connect_timeout=3
            )
            conn.close()
            self.mode = "MYSQL"
            self.mysql_error = None
            return True
        except Exception as e:
            self.mode = "SQLITE_FALLBACK"
            self.mysql_error = str(e)
            self._ensure_sqlite_initialized()
            return False

    def get_mysql_connection(self):
        return pymysql.connect(
            host=self.host,
            port=self.port,
            user=self.user,
            password=self.password,
            database=self.database,
            charset='utf8mb4',
            cursorclass=pymysql.cursors.DictCursor,
            autocommit=True
        )

    def get_sqlite_connection(self):
        conn = sqlite3.connect(SQLITE_FALLBACK_PATH)
        conn.row_factory = sqlite3.Row
        return conn

    def execute_query(self, query: str, params: Optional[Tuple] = None) -> List[Dict[str, Any]]:
        """Executes a SELECT query and returns rows as dictionaries."""
        if self.mode == "MYSQL":
            try:
                conn = self.get_mysql_connection()
                with conn.cursor() as cursor:
                    cursor.execute(query, params or ())
                    results = cursor.fetchall()
                conn.close()
                return results
            except Exception as e:
                # If MySQL fails during runtime, fall back
                print(f"[DB Warning] MySQL query failed: {e}. Falling back to local storage.")
                self.mode = "SQLITE_FALLBACK"

        # SQLite query execution
        conn = self.get_sqlite_connection()
        cursor = conn.cursor()
        try:
            # Replace MySQL specific syntax for SQLite compatibility in fallback mode
            sqlite_query = query.replace("CURDATE()", "date('now')")
            sqlite_query = sqlite_query.replace("NOW()", "datetime('now')")
            sqlite_query = sqlite_query.replace("DATE_ADD(CURDATE(), INTERVAL 30 DAY)", "date('now', '+30 days')")
            sqlite_query = sqlite_query.replace("DATE_ADD(date('now'), INTERVAL 30 DAY)", "date('now', '+30 days')")
            sqlite_query = sqlite_query.replace("%s", "?")
            cursor.execute(sqlite_query, params or ())
            rows = cursor.fetchall()
            results = [dict(row) for row in rows]
            conn.close()
            return results
        except Exception as e:
            conn.close()
            raise e

    def execute_mutation(self, query: str, params: Optional[Tuple] = None) -> int:
        """Executes INSERT, UPDATE, DELETE queries and returns affected rows/lastrowid."""
        if self.mode == "MYSQL":
            conn = self.get_mysql_connection()
            try:
                with conn.cursor() as cursor:
                    cursor.execute(query, params or ())
                    last_id = cursor.lastrowid
                conn.commit()
                conn.close()
                return last_id
            except Exception as e:
                conn.rollback()
                conn.close()
                raise e

        conn = self.get_sqlite_connection()
        try:
            cursor = conn.cursor()
            sqlite_query = query.replace("CURDATE()", "date('now')")
            sqlite_query = sqlite_query.replace("NOW()", "datetime('now')")
            sqlite_query = sqlite_query.replace("%s", "?")
            cursor.execute(sqlite_query, params or ())
            last_id = cursor.lastrowid
            conn.commit()
            conn.close()
            return last_id
        except Exception as e:
            conn.rollback()
            conn.close()
            raise e

    def _ensure_sqlite_initialized(self):
        """Initializes fallback database if MySQL is not immediately available."""
        conn = sqlite3.connect(SQLITE_FALLBACK_PATH)
        cursor = conn.cursor()
        
        # Check if tables exist
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='PROPERTY'")
        if cursor.fetchone():
            conn.close()
            return

        # Create basic tables for fallback preview
        cursor.executescript("""
            CREATE TABLE IF NOT EXISTS PROPERTY_TYPE (
                type_id INTEGER PRIMARY KEY AUTOINCREMENT,
                type_name TEXT UNIQUE,
                description TEXT
            );

            CREATE TABLE IF NOT EXISTS OWNER (
                owner_id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT,
                last_name TEXT,
                email TEXT UNIQUE,
                phone TEXT,
                tax_id TEXT,
                address TEXT,
                city TEXT,
                state TEXT
            );

            CREATE TABLE IF NOT EXISTS AGENT (
                agent_id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT,
                last_name TEXT,
                email TEXT UNIQUE,
                phone TEXT,
                license_number TEXT UNIQUE,
                commission_rate REAL DEFAULT 5.0,
                status TEXT DEFAULT 'ACTIVE'
            );

            CREATE TABLE IF NOT EXISTS PROPERTY (
                property_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                type_id INTEGER,
                owner_id INTEGER,
                agent_id INTEGER,
                address_line1 TEXT,
                address_line2 TEXT,
                city TEXT,
                state TEXT,
                zip_code TEXT,
                square_feet INTEGER,
                bedrooms INTEGER,
                bathrooms REAL,
                monthly_rent REAL,
                security_deposit_amount REAL,
                availability_status TEXT DEFAULT 'AVAILABLE',
                image_url TEXT
            );

            CREATE TABLE IF NOT EXISTS TENANT (
                tenant_id INTEGER PRIMARY KEY AUTOINCREMENT,
                first_name TEXT,
                last_name TEXT,
                email TEXT UNIQUE,
                phone TEXT,
                employment_status TEXT,
                annual_income REAL,
                emergency_contact TEXT,
                status TEXT DEFAULT 'ACTIVE'
            );

            CREATE TABLE IF NOT EXISTS LEASE (
                lease_id INTEGER PRIMARY KEY AUTOINCREMENT,
                property_id INTEGER,
                primary_tenant_id INTEGER,
                agent_id INTEGER,
                start_date TEXT,
                end_date TEXT,
                rent_amount REAL,
                deposit_required REAL,
                payment_due_day INTEGER DEFAULT 1,
                lease_status TEXT DEFAULT 'ACTIVE',
                renewal_status TEXT DEFAULT 'NONE'
            );

            CREATE TABLE IF NOT EXISTS RENT_PAYMENT (
                payment_id INTEGER PRIMARY KEY AUTOINCREMENT,
                lease_id INTEGER,
                amount_due REAL,
                amount_paid REAL DEFAULT 0,
                due_date TEXT,
                payment_date TEXT,
                payment_method TEXT,
                payment_status TEXT DEFAULT 'PENDING',
                transaction_reference TEXT,
                notes TEXT
            );

            CREATE TABLE IF NOT EXISTS SECURITY_DEPOSIT (
                deposit_id INTEGER PRIMARY KEY AUTOINCREMENT,
                lease_id INTEGER UNIQUE,
                total_deposit_amount REAL,
                paid_amount REAL DEFAULT 0,
                received_date TEXT,
                refund_amount REAL DEFAULT 0,
                deductions REAL DEFAULT 0,
                deduction_reason TEXT,
                deposit_status TEXT DEFAULT 'PENDING'
            );

            CREATE TABLE IF NOT EXISTS MAINTENANCE_REQUEST (
                request_id INTEGER PRIMARY KEY AUTOINCREMENT,
                property_id INTEGER,
                tenant_id INTEGER,
                issue_title TEXT,
                description TEXT,
                priority TEXT DEFAULT 'MEDIUM',
                status TEXT DEFAULT 'REPORTED',
                estimated_cost REAL DEFAULT 0,
                actual_cost REAL DEFAULT 0,
                request_date TEXT DEFAULT (datetime('now')),
                resolved_date TEXT
            );
        """)

        # Insert seed records
        cursor.executescript("""
            INSERT OR IGNORE INTO PROPERTY_TYPE (type_id, type_name, description) VALUES
            (1, 'Single Unit (Apartment)', 'Modern self-contained apartment unit'),
            (2, 'Luxury Penthouse', 'High-end rooftop property with views'),
            (3, 'Suburban Villa', 'Standalone home with garden'),
            (4, 'Commercial Studio', 'Urban live-work space'),
            (5, 'Townhouse / Duplex', 'Multi-level connected residential home');

            INSERT OR IGNORE INTO OWNER (owner_id, first_name, last_name, email, phone, tax_id, address, city, state) VALUES
            (1, 'Ramesh', 'Sharma', 'ramesh.sharma@gmail.com', '+91-98111-22334', 'PAN-ABCPS1234F', '12 Barakhamba Road', 'New Delhi', 'DL'),
            (2, 'Rajesh', 'Verma', 'rajesh.verma@outlook.com', '+91-98222-33445', 'PAN-BHYPV5678K', '45 Hill Road, Bandra West', 'Mumbai', 'MH'),
            (3, 'Priya', 'Patel', 'priya.patel@gmail.com', '+91-98333-44556', 'PAN-CKLPP9012M', '78 SG Highway, Bodakdev', 'Ahmedabad', 'GJ'),
            (4, 'Anita', 'Desai', 'anita.desai@yahoo.com', '+91-98444-55667', 'PAN-DMQPD3456Q', '22 Indiranagar 100ft Road', 'Bengaluru', 'KA');

            INSERT OR IGNORE INTO AGENT (agent_id, first_name, last_name, email, phone, license_number, commission_rate, status) VALUES
            (1, 'Sahil', 'Athar', 'sahil.athar@propio.in', '+91-98765-43210', 'AG-LIC-IND-2026-01', 5.0, 'ACTIVE');

            INSERT OR IGNORE INTO PROPERTY (property_id, title, type_id, owner_id, agent_id, address_line1, address_line2, city, state, zip_code, square_feet, bedrooms, bathrooms, monthly_rent, security_deposit_amount, availability_status, image_url) VALUES
            (1, 'Gulmohar Residency Apt 4B', 1, 1, 1, 'Plot 271, Gomti Nagar', 'Phase 2', 'Lucknow', 'UP', '226010', 950, 2, 2.0, 22000.00, 44000.00, 'OCCUPIED', 'https://images.unsplash.com/photo-1545324418-cc1a3fa10c00?auto=format&fit=crop&w=600&q=80'),
            (2, 'Shivalik Luxury Villa', 3, 2, 1, 'Bandra West Promenade', 'Bungalow 25', 'Mumbai', 'MH', '400050', 2850, 4, 3.5, 125000.00, 300000.00, 'OCCUPIED', 'https://images.unsplash.com/photo-1512917774080-9991f1c4c750?auto=format&fit=crop&w=600&q=80'),
            (3, 'Skyline Heights Penthouse', 2, 1, 1, 'Barakhamba Towers', 'Floor 18', 'New Delhi', 'DL', '110001', 3200, 4, 4.5, 150000.00, 350000.00, 'OCCUPIED', 'https://images.unsplash.com/photo-1600585154340-be6161a56a0c?auto=format&fit=crop&w=600&q=80'),
            (4, 'Green Valley Lake Villa', 3, 4, 1, 'Whitefield Main Road', 'Villa 12', 'Bengaluru', 'KA', '560066', 3100, 4, 3.0, 68000.00, 150000.00, 'AVAILABLE', 'https://images.unsplash.com/photo-1580587771525-78b9dba3b914?auto=format&fit=crop&w=600&q=80'),
            (5, 'Cyber City Creator Studio', 4, 3, 1, 'DLF Cyber City Phase 2', 'Tower B', 'Gurugram', 'HR', '122002', 850, 1, 1.0, 42000.00, 84000.00, 'AVAILABLE', 'https://images.unsplash.com/photo-1502672260266-1c1ef2d93688?auto=format&fit=crop&w=600&q=80'),
            (6, 'Ganga Enclave Family Duplex', 5, 1, 1, 'Sector 62 Institutional Area', 'Block C', 'Noida', 'UP', '201301', 1700, 3, 2.5, 36000.00, 72000.00, 'UNDER_MAINTENANCE', 'https://images.unsplash.com/photo-1600596542815-ffad4c1539a9?auto=format&fit=crop&w=600&q=80');

            INSERT OR IGNORE INTO TENANT (tenant_id, first_name, last_name, email, phone, employment_status, annual_income, emergency_contact, status) VALUES
            (1, 'Rohan', 'Mehta', 'rohan.mehta@gmail.com', '+91-99111-12345', 'Senior Software Engineer', 1800000.00, 'Sunita Mehta', 'ACTIVE'),
            (2, 'Neha', 'Kapoor', 'neha.kapoor@gmail.com', '+91-99222-23456', 'Financial Analyst', 2400000.00, 'Vikram Kapoor', 'ACTIVE'),
            (3, 'Amit', 'Verma', 'amit.verma@gmail.com', '+91-99333-34567', 'Product VP', 3200000.00, 'Pooja Verma', 'ACTIVE'),
            (4, 'Pooja', 'Singh', 'pooja.singh@gmail.com', '+91-99444-45678', 'Surgeon / Specialist', 2200000.00, 'Dr. Rajendra Singh', 'ACTIVE'),
            (5, 'Rahul', 'Malhotra', 'rahul.malhotra@gmail.com', '+91-99555-56789', 'Marketing Director', 2100000.00, 'Kavita Malhotra', 'ACTIVE');

            INSERT OR IGNORE INTO LEASE (lease_id, property_id, primary_tenant_id, agent_id, start_date, end_date, rent_amount, deposit_required, payment_due_day, lease_status, renewal_status) VALUES
            (1, 1, 1, 1, '2026-01-01', '2026-12-31', 22000.00, 44000.00, 1, 'ACTIVE', 'NONE'),
            (2, 2, 1, 1, '2026-02-01', '2027-01-31', 125000.00, 300000.00, 5, 'ACTIVE', 'REQUESTED'),
            (3, 3, 1, 1, '2025-06-01', '2026-05-31', 150000.00, 350000.00, 1, 'ACTIVE', 'APPROVED'),
            (4, 1, 4, 1, '2025-11-24', '2026-11-24', 26000.00, 52000.00, 1, 'ACTIVE', 'REQUESTED');

            INSERT OR IGNORE INTO RENT_PAYMENT (payment_id, lease_id, amount_due, amount_paid, due_date, payment_date, payment_method, payment_status, notes) VALUES
            (1, 1, 22000.00, 0.00, '2026-11-01', NULL, NULL, 'OVERDUE', 'November rent overdue'),
            (2, 2, 125000.00, 0.00, '2026-12-05', NULL, NULL, 'PENDING', 'Upcoming rent installment'),
            (3, 3, 150000.00, 150000.00, '2026-10-01', '2026-10-01', 'BANK_TRANSFER', 'PAID', 'RTGS transfer received'),
            (4, 1, 22000.00, 22000.00, '2026-10-01', '2026-10-01', 'UPI', 'PAID', 'October rent via UPI');

            INSERT OR IGNORE INTO MAINTENANCE_REQUEST (request_id, property_id, tenant_id, issue_title, description, priority, status, estimated_cost, actual_cost) VALUES
            (1, 1, 1, 'Bathroom Pipe Water Seepage', 'Under sink leak observed in main bathroom vanity.', 'MEDIUM', 'RESOLVED', 250.00, 220.00),
            (2, 2, 2, 'Central HVAC Air Filter Replacement', 'Routine seasonal HVAC filter check.', 'LOW', 'RESOLVED', 180.00, 175.00),
            (3, 6, 2, 'Exterior Balcony Waterproofing', 'Minor caulking deterioration on balcony deck.', 'MEDIUM', 'IN_PROGRESS', 650.00, 0.00);
        """)

        conn.commit()
        conn.close()

db = DatabaseManager()
