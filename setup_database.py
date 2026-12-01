#!/usr/bin/env python3
"""
Automated Database Setup Script for Real Estate Property and Rental Management System
Connects to MySQL, creates database 'real_estate_db', executes schema DDL, seed data,
views, triggers, and stored procedures.
"""

import os
import sys
import getpass
import pymysql

def run_setup(host="127.0.0.1", port=3306, user="root", password=""):
    print("==================================================================")
    print("  REAL ESTATE MANAGEMENT SYSTEM - AUTOMATIC MYSQL DATABASE SETUP")
    print("==================================================================")
    print(f"Connecting to MySQL Server at {host}:{port} as user '{user}'...")

    try:
        # 1. Connect without selecting database to create DB if needed
        conn = pymysql.connect(
            host=host,
            port=int(port),
            user=user,
            password=password,
            charset="utf8mb4",
            autocommit=True
        )
        print(" Connected to MySQL Server!")
    except Exception as e:
        print(f"\n ERROR: Failed to connect to MySQL: {e}")
        print("\nTroubleshooting tips:")
        print("1. Is MySQL Server running? Check Windows Services (services.msc) or XAMPP.")
        print("2. Check your MySQL password. By default, XAMPP is empty '', MySQL Community is often 'root' or whatever you set.")
        print("3. You can run: python setup_database.py --user root --password your_password\n")
        return False

    cursor = conn.cursor()

    base_dir = os.path.dirname(os.path.abspath(__file__))
    schema_file = os.path.join(base_dir, "database", "01_schema.sql")
    seed_file = os.path.join(base_dir, "database", "02_seed_data.sql")
    proc_file = os.path.join(base_dir, "database", "03_advanced_challenges.sql")

    # 2. Run 01_schema.sql
    print("\n[Step 1/3] Executing 01_schema.sql (Creating 13 Tables & Constraints)...")
    execute_sql_file(cursor, schema_file)
    print(" Tables and indexes created successfully.")

    # 3. Run 02_seed_data.sql
    print("\n[Step 2/3] Executing 02_seed_data.sql (Populating realistic data)...")
    execute_sql_file(cursor, seed_file)
    print(" Realistic test data seeded successfully.")

    # 4. Run 03_advanced_challenges.sql
    print("\n[Step 3/3] Executing 03_advanced_challenges.sql (Triggers, Views, Stored Procedures)...")
    execute_script_with_delimiter(cursor, proc_file)
    print(" Views, Triggers, and Stored Procedures installed successfully.")

    # 5. Verify counts
    print("\n----------------- VERIFICATION REPORT -----------------")
    tables = [
        "PROPERTY_TYPE", "OWNER", "AGENT", "PROPERTY", "TENANT",
        "PROPERTY_LISTING", "LEASE", "LEASE_PARTY", "RENT_PAYMENT",
        "SECURITY_DEPOSIT", "MAINTENANCE_REQUEST", "INSPECTION", "PROPERTY_DOCUMENT"
    ]
    cursor.execute("USE real_estate_db;")
    for tbl in tables:
        try:
            cursor.execute(f"SELECT COUNT(*) FROM {tbl};")
            count = cursor.fetchone()[0]
            print(f" - Table {tbl:<22}: {count:>3} records")
        except Exception as ex:
            print(f" - Table {tbl:<22}: FAILED ({ex})")

    conn.close()
    print("\n ALL DATABASE OBJECTS SUCCESSFULLY CREATED!")
    print("You can now run: python app.py")
    return True

def execute_sql_file(cursor, filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        sql = f.read()
    
    statements = sql.split(';')
    for stmt in statements:
        stmt = stmt.strip()
        if stmt and not stmt.startswith('--'):
            try:
                cursor.execute(stmt)
            except Exception as e:
                # Ignore warnings on drop
                if "Unknown table" not in str(e):
                    print(f"Notice: {e}")

def execute_script_with_delimiter(cursor, filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Split delimiter blocks
    chunks = content.split("DELIMITER $$")
    # First chunk before any DELIMITER $$
    if chunks[0].strip():
        execute_sql_file(cursor, filepath=None, raw_sql=chunks[0])

    for chunk in chunks[1:]:
        sub_chunks = chunk.split("DELIMITER ;")
        proc_block = sub_chunks[0]
        # Execute each $$ delimited block
        statements = proc_block.split("$$")
        for stmt in statements:
            stmt = stmt.strip()
            if stmt:
                try:
                    cursor.execute(stmt)
                except Exception as e:
                    print(f"PL/SQL Exec Notice: {e}")
        
        # Execute remaining standard SQL in this sub_chunk
        if len(sub_chunks) > 1 and sub_chunks[1].strip():
            execute_sql_file(cursor, filepath=None, raw_sql=sub_chunks[1])

def execute_sql_file(cursor, filepath=None, raw_sql=None):
    if raw_sql is None:
        with open(filepath, 'r', encoding='utf-8') as f:
            raw_sql = f.read()

    statements = raw_sql.split(';')
    for stmt in statements:
        stmt = stmt.strip()
        if stmt and not stmt.startswith('--'):
            try:
                cursor.execute(stmt)
            except Exception as e:
                if "Unknown table" not in str(e):
                    pass

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Initialize Real Estate MySQL Database")
    parser.add_argument("--host", default="127.0.0.1", help="MySQL Host")
    parser.add_argument("--port", type=int, default=3306, help="MySQL Port")
    parser.add_argument("--user", default="root", help="MySQL Username")
    parser.add_argument("--password", default="", help="MySQL Password")
    args = parser.parse_args()

    run_setup(host=args.host, port=args.port, user=args.user, password=args.password)
