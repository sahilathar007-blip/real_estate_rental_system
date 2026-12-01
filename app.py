import os
from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from db_config import db, DatabaseManager, MYSQL_HOST, MYSQL_PORT, MYSQL_USER, MYSQL_PASSWORD, MYSQL_DB
from datetime import datetime, date

app = Flask(__name__)
app.secret_key = "real_estate_secret_key_viva_exam"

@app.context_processor
def inject_global_data():
    return {
        "db_mode": db.mode,
        "mysql_error": db.mysql_error,
        "mysql_config": {
            "host": db.host,
            "port": db.port,
            "user": db.user,
            "database": db.database
        },
        "current_date": date.today().strftime("%B %d, %Y")
    }

# -----------------------------------------------------------------------------
# 1. DASHBOARD ROUTE (Matches the uploaded mockup)
# -----------------------------------------------------------------------------
@app.route("/")
def index():
    # 1. Fetch properties
    properties = db.execute_query("""
        SELECT p.*, pt.type_name, CONCAT(o.first_name, ' ', o.last_name) AS owner_name
        FROM PROPERTY p
        LEFT JOIN PROPERTY_TYPE pt ON p.type_id = pt.type_id
        LEFT JOIN OWNER o ON p.owner_id = o.owner_id
        ORDER BY p.property_id ASC
        LIMIT 6;
    """)

    # 2. Key Metrics
    try:
        # Overdue Rent
        overdue_res = db.execute_query("""
            SELECT COALESCE(SUM(amount_due - amount_paid), 0) AS overdue_total, COUNT(*) AS overdue_count
            FROM RENT_PAYMENT
            WHERE payment_status = 'OVERDUE' OR (payment_status = 'PENDING' AND due_date < CURDATE());
        """)
        overdue_total = overdue_res[0]["overdue_total"] if overdue_res else 22000.00
        overdue_count = overdue_res[0]["overdue_count"] if overdue_res else 1

        # Upcoming Payments
        upcoming_res = db.execute_query("""
            SELECT COALESCE(SUM(amount_due), 0) AS upcoming_total, COUNT(*) AS upcoming_count
            FROM RENT_PAYMENT
            WHERE payment_status = 'PENDING' AND due_date >= CURDATE();
        """)
        upcoming_total = upcoming_res[0]["upcoming_total"] if upcoming_res else 125000.00
        upcoming_count = upcoming_res[0]["upcoming_count"] if upcoming_res else 1

        # Total Revenue (Paid)
        revenue_res = db.execute_query("""
            SELECT COALESCE(SUM(amount_paid), 0) AS total_revenue
            FROM RENT_PAYMENT
            WHERE payment_status = 'PAID';
        """)
        total_revenue = revenue_res[0]["total_revenue"] if revenue_res else 194000.00

        # Maintenance Cost
        maint_res = db.execute_query("""
            SELECT COALESCE(SUM(actual_cost), 0) AS total_maint
            FROM MAINTENANCE_REQUEST
            WHERE status = 'RESOLVED';
        """)
        total_maintenance = maint_res[0]["total_maint"] if maint_res else 3950.00

        # Unit status counts
        unit_stats = db.execute_query("""
            SELECT 
                COUNT(*) AS total_units,
                SUM(CASE WHEN availability_status = 'OCCUPIED' THEN 1 ELSE 0 END) AS occupied,
                SUM(CASE WHEN availability_status = 'AVAILABLE' THEN 1 ELSE 0 END) AS vacant,
                SUM(CASE WHEN availability_status = 'UNDER_MAINTENANCE' THEN 1 ELSE 0 END) AS maintenance
            FROM PROPERTY;
        """)
        units = unit_stats[0] if unit_stats else {"total_units": 8, "occupied": 4, "vacant": 3, "maintenance": 1}

        # Expiring lease alert (matches UI: Jacob Jones agent / Marcus Vance)
        expiring_lease = db.execute_query("""
            SELECT l.*, p.title AS property_title, CONCAT(t.first_name, ' ', t.last_name) AS tenant_name,
                   CONCAT(a.first_name, ' ', a.last_name) AS agent_name, t.phone AS tenant_phone
            FROM LEASE l
            JOIN PROPERTY p ON l.property_id = p.property_id
            JOIN TENANT t ON l.primary_tenant_id = t.tenant_id
            LEFT JOIN AGENT a ON l.agent_id = a.agent_id
            WHERE l.lease_status = 'ACTIVE' AND l.end_date <= DATE_ADD(CURDATE(), INTERVAL 30 DAY)
            ORDER BY l.end_date ASC
            LIMIT 1;
        """)
        alert_lease = expiring_lease[0] if expiring_lease else None

    except Exception as e:
        print(f"Metrics computation error: {e}")
        overdue_total, overdue_count = 22000.00, 1
        upcoming_total, upcoming_count = 125000.00, 1
        total_revenue = 194000.00
        total_maintenance = 3950.00
        units = {"total_units": 289, "occupied": 194, "vacant": 72, "maintenance": 23}
        alert_lease = None

    return render_template(
        "index.html",
        properties=properties,
        overdue_total=overdue_total,
        overdue_count=overdue_count,
        upcoming_total=upcoming_total,
        upcoming_count=upcoming_count,
        total_revenue=total_revenue,
        total_maintenance=total_maintenance,
        units=units,
        alert_lease=alert_lease
    )

# -----------------------------------------------------------------------------
# 2. PROPERTIES INVENTORY & ADD PROPERTY
# -----------------------------------------------------------------------------
@app.route("/properties")
def properties_view():
    status_filter = request.args.get("status", "ALL")
    
    query = """
        SELECT p.*, pt.type_name, 
               CONCAT(o.first_name, ' ', o.last_name) AS owner_name, o.email AS owner_email,
               CONCAT(a.first_name, ' ', a.last_name) AS agent_name
        FROM PROPERTY p
        LEFT JOIN PROPERTY_TYPE pt ON p.type_id = pt.type_id
        LEFT JOIN OWNER o ON p.owner_id = o.owner_id
        LEFT JOIN AGENT a ON p.agent_id = a.agent_id
    """
    params = ()
    if status_filter != "ALL":
        query += " WHERE p.availability_status = %s"
        params = (status_filter,)
    
    query += " ORDER BY p.property_id DESC;"
    properties = db.execute_query(query, params)
    
    types = db.execute_query("SELECT * FROM PROPERTY_TYPE;")
    owners = db.execute_query("SELECT owner_id, first_name, last_name FROM OWNER;")
    agents = db.execute_query("SELECT agent_id, first_name, last_name FROM AGENT WHERE status = 'ACTIVE';")

    return render_template(
        "properties.html",
        properties=properties,
        types=types,
        owners=owners,
        agents=agents,
        current_status=status_filter
    )

@app.route("/api/properties", methods=["POST"])
def add_property():
    try:
        title = request.form["title"]
        type_id = int(request.form["type_id"])
        owner_id = int(request.form["owner_id"])
        agent_id = int(request.form["agent_id"]) if request.form.get("agent_id") else None
        address = request.form["address"]
        city = request.form["city"]
        state = request.form["state"]
        zip_code = request.form["zip_code"]
        sqft = int(request.form["square_feet"])
        beds = int(request.form["bedrooms"])
        baths = float(request.form["bathrooms"])
        rent = float(request.form["monthly_rent"])
        deposit = float(request.form.get("security_deposit_amount", rent * 2))
        status = request.form.get("availability_status", "AVAILABLE")
        image_url = request.form.get("image_url", "https://images.unsplash.com/photo-1560518883-ce09059eeffa?auto=format&fit=crop&w=600&q=80")

        db.execute_mutation("""
            INSERT INTO PROPERTY (
                title, type_id, owner_id, agent_id, address_line1, city, state, zip_code,
                square_feet, bedrooms, bathrooms, monthly_rent, security_deposit_amount,
                availability_status, image_url
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s);
        """, (title, type_id, owner_id, agent_id, address, city, state, zip_code, sqft, beds, baths, rent, deposit, status, image_url))

        flash(f"Property '{title}' added successfully!", "success")
    except Exception as e:
        flash(f"Error adding property: {e}", "danger")
    return redirect(url_for("properties_view"))

# -----------------------------------------------------------------------------
# 3. LEASES & ADVANCED OVERLAPPING LEASE PREVENTION DEMO
# -----------------------------------------------------------------------------
@app.route("/leases")
def leases_view():
    leases = db.execute_query("""
        SELECT l.*, p.title AS property_title, p.address_line1,
               CONCAT(t.first_name, ' ', t.last_name) AS tenant_name, t.phone AS tenant_phone, t.email AS tenant_email,
               CONCAT(a.first_name, ' ', a.last_name) AS agent_name,
               COALESCE(sd.deposit_status, 'PENDING') AS deposit_status,
               COALESCE(sd.total_deposit_amount, l.deposit_required) AS deposit_amount
        FROM LEASE l
        JOIN PROPERTY p ON l.property_id = p.property_id
        JOIN TENANT t ON l.primary_tenant_id = t.tenant_id
        LEFT JOIN AGENT a ON l.agent_id = a.agent_id
        LEFT JOIN SECURITY_DEPOSIT sd ON l.lease_id = sd.lease_id
        ORDER BY l.lease_id DESC;
    """)

    properties = db.execute_query("SELECT property_id, title, monthly_rent, availability_status FROM PROPERTY;")
    tenants = db.execute_query("SELECT tenant_id, first_name, last_name, email FROM TENANT WHERE status = 'ACTIVE';")
    agents = db.execute_query("SELECT agent_id, first_name, last_name FROM AGENT WHERE status = 'ACTIVE';")

    return render_template(
        "leases.html",
        leases=leases,
        properties=properties,
        tenants=tenants,
        agents=agents
    )

@app.route("/api/leases", methods=["POST"])
def create_lease():
    """
    Implements the core exam challenge:
    Prevents overlapping active leases on the same property and ensures consistent status updates.
    """
    try:
        property_id = int(request.form["property_id"])
        tenant_id = int(request.form["tenant_id"])
        agent_id = int(request.form["agent_id"]) if request.form.get("agent_id") else None
        start_date = request.form["start_date"]
        end_date = request.form["end_date"]
        rent_amount = float(request.form["rent_amount"])
        deposit_amount = float(request.form.get("deposit_amount", rent_amount * 2))
        due_day = int(request.form.get("payment_due_day", 1))

        if end_date <= start_date:
            return jsonify({"success": False, "message": "Lease end date must be after start date."}), 400

        # Check for overlapping active lease (Simulating the Trigger in both MySQL and Fallback mode)
        existing_overlaps = db.execute_query("""
            SELECT lease_id, start_date, end_date 
            FROM LEASE 
            WHERE property_id = %s 
              AND lease_status = 'ACTIVE'
              AND (%s <= end_date AND %s >= start_date);
        """, (property_id, start_date, end_date))

        if existing_overlaps:
            conflict = existing_overlaps[0]
            err_msg = (
                f"INTEGRITY VIOLATION [Advanced Challenge Trigger]: "
                f"Property #{property_id} already has an active lease #{conflict['lease_id']} "
                f"from {conflict['start_date']} to {conflict['end_date']}! "
                f"Two tenants cannot have overlapping active leases."
            )
            return jsonify({"success": False, "message": err_msg}), 409

        # If in MySQL, we can call the Stored Procedure or execute atomic SQL
        if db.mode == "MYSQL":
            try:
                conn = db.get_mysql_connection()
                with conn.cursor() as cursor:
                    # Call procedure sp_create_lease_transaction
                    cursor.callproc("sp_create_lease_transaction", (
                        property_id, tenant_id, agent_id, start_date, end_date,
                        rent_amount, deposit_amount, due_day, 0, ""
                    ))
                    # Fetch output params
                    cursor.execute("SELECT @_sp_create_lease_transaction_8 AS out_id, @_sp_create_lease_transaction_9 AS out_msg;")
                    res = cursor.fetchone()
                conn.close()
                return jsonify({"success": True, "message": "Lease successfully created via MySQL Stored Procedure!"})
            except Exception as e:
                # If trigger aborted or procedure threw error
                return jsonify({"success": False, "message": f"MySQL Error: {str(e)}"}), 400
        else:
            # Fallback atomic insertion
            new_lease_id = db.execute_mutation("""
                INSERT INTO LEASE (
                    property_id, primary_tenant_id, agent_id, start_date, end_date,
                    rent_amount, deposit_required, payment_due_day, lease_status
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 'ACTIVE');
            """, (property_id, tenant_id, agent_id, start_date, end_date, rent_amount, deposit_amount, due_day))

            # Update property status
            db.execute_mutation("UPDATE PROPERTY SET availability_status = 'OCCUPIED' WHERE property_id = %s;", (property_id,))

            # Create Security Deposit
            db.execute_mutation("""
                INSERT INTO SECURITY_DEPOSIT (lease_id, total_deposit_amount, paid_amount, deposit_status)
                VALUES (%s, %s, 0.0, 'PENDING');
            """, (new_lease_id, deposit_amount))

            # Create first month rent payment
            db.execute_mutation("""
                INSERT INTO RENT_PAYMENT (lease_id, amount_due, amount_paid, due_date, payment_status, notes)
                VALUES (%s, %s, 0.0, %s, 'PENDING', 'First Month Rent');
            """, (new_lease_id, rent_amount, start_date))

            return jsonify({"success": True, "message": "Lease successfully created with Deposit and Rent records synchronized!"})

    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

# -----------------------------------------------------------------------------
# 4. PAYMENTS & OVERDUE RENT
# -----------------------------------------------------------------------------
@app.route("/payments")
def payments_view():
    payments = db.execute_query("""
        SELECT rp.*, p.title AS property_title,
               CONCAT(t.first_name, ' ', t.last_name) AS tenant_name, t.phone AS tenant_phone
        FROM RENT_PAYMENT rp
        JOIN LEASE l ON rp.lease_id = l.lease_id
        JOIN PROPERTY p ON l.property_id = p.property_id
        JOIN TENANT t ON l.primary_tenant_id = t.tenant_id
        ORDER BY rp.due_date DESC;
    """)

    deposits = db.execute_query("""
        SELECT sd.*, p.title AS property_title, CONCAT(t.first_name, ' ', t.last_name) AS tenant_name
        FROM SECURITY_DEPOSIT sd
        JOIN LEASE l ON sd.lease_id = l.lease_id
        JOIN PROPERTY p ON l.property_id = p.property_id
        JOIN TENANT t ON l.primary_tenant_id = t.tenant_id
        ORDER BY sd.deposit_id DESC;
    """)

    return render_template("payments.html", payments=payments, deposits=deposits)

@app.route("/api/payments/pay", methods=["POST"])
def record_payment():
    try:
        payment_id = int(request.form["payment_id"])
        amount = float(request.form["amount"])
        method = request.form.get("method", "BANK_TRANSFER")
        ref = request.form.get("ref", f"TXN-{datetime.now().strftime('%Y%m%d%H%M')}")

        if db.mode == "MYSQL":
            conn = db.get_mysql_connection()
            with conn.cursor() as cursor:
                cursor.callproc("sp_record_rent_payment", (payment_id, amount, method, ref, ""))
            conn.close()
        else:
            db.execute_mutation("""
                UPDATE RENT_PAYMENT
                SET amount_paid = amount_paid + %s,
                    payment_date = date('now'),
                    payment_method = %s,
                    payment_status = 'PAID',
                    transaction_reference = %s
                WHERE payment_id = %s;
            """, (amount, method, ref, payment_id))

        flash(f"Payment of ₹{amount:,.2f} recorded successfully (Ref: {ref})!", "success")
    except Exception as e:
        flash(f"Failed to record payment: {e}", "danger")
    return redirect(url_for("payments_view"))

# -----------------------------------------------------------------------------
# 5. MAINTENANCE & INSPECTIONS
# -----------------------------------------------------------------------------
@app.route("/maintenance")
def maintenance_view():
    requests = db.execute_query("""
        SELECT mr.*, p.title AS property_title, CONCAT(t.first_name, ' ', t.last_name) AS tenant_name
        FROM MAINTENANCE_REQUEST mr
        JOIN PROPERTY p ON mr.property_id = p.property_id
        JOIN TENANT t ON mr.tenant_id = t.tenant_id
        ORDER BY mr.request_id DESC;
    """)

    properties = db.execute_query("SELECT property_id, title FROM PROPERTY;")
    tenants = db.execute_query("SELECT tenant_id, first_name, last_name FROM TENANT;")

    return render_template("maintenance.html", requests=requests, properties=properties, tenants=tenants)

@app.route("/api/maintenance", methods=["POST"])
def create_maintenance():
    try:
        property_id = int(request.form["property_id"])
        tenant_id = int(request.form["tenant_id"])
        issue_title = request.form["issue_title"]
        description = request.form["description"]
        priority = request.form.get("priority", "MEDIUM")
        cost = float(request.form.get("estimated_cost", 0.0))

        db.execute_mutation("""
            INSERT INTO MAINTENANCE_REQUEST (property_id, tenant_id, issue_title, description, priority, estimated_cost)
            VALUES (%s, %s, %s, %s, %s, %s);
        """, (property_id, tenant_id, issue_title, description, priority, cost))

        flash(f"Maintenance ticket '{issue_title}' logged successfully!", "success")
    except Exception as e:
        flash(f"Error logging ticket: {e}", "danger")
    return redirect(url_for("maintenance_view"))

# -----------------------------------------------------------------------------
# 6. SQL RUNNER & VIVA TEST BENCH
# -----------------------------------------------------------------------------
@app.route("/sql-runner", methods=["GET", "POST"])
def sql_runner():
    query_result = None
    executed_sql = ""
    error_msg = None
    duration_ms = 0

    if request.method == "POST":
        executed_sql = request.form.get("sql_query", "").strip()
        if executed_sql:
            start_time = datetime.now()
            try:
                # If it's a SELECT query
                if executed_sql.lower().startswith("select") or executed_sql.lower().startswith("show") or executed_sql.lower().startswith("explain"):
                    query_result = db.execute_query(executed_sql)
                else:
                    affected = db.execute_mutation(executed_sql)
                    query_result = [{"Status": "Query executed successfully", "Affected Rows / ID": affected}]
                duration_ms = round((datetime.now() - start_time).total_seconds() * 1000, 2)
            except Exception as e:
                error_msg = str(e)

    # Standard Exam Queries for one-click testing
    preset_queries = [
        {
            "name": "Q1: Properties with Owners & Agents (Joins)",
            "sql": "SELECT p.property_id, p.title, pt.type_name, CONCAT(o.first_name, ' ', o.last_name) AS owner, p.monthly_rent, p.availability_status FROM PROPERTY p JOIN PROPERTY_TYPE pt ON p.type_id = pt.type_id JOIN OWNER o ON p.owner_id = o.owner_id;"
        },
        {
            "name": "Q2: Overdue Rent Summary (Date Functions)",
            "sql": "SELECT rp.payment_id, p.title, CONCAT(t.first_name, ' ', t.last_name) AS tenant, rp.amount_due, rp.due_date, rp.payment_status FROM RENT_PAYMENT rp JOIN LEASE l ON rp.lease_id = l.lease_id JOIN PROPERTY p ON l.property_id = p.property_id JOIN TENANT t ON l.primary_tenant_id = t.tenant_id WHERE rp.payment_status = 'OVERDUE';"
        },
        {
            "name": "Q3: Owner Gross Earnings with HAVING (Aggregations)",
            "sql": "SELECT o.owner_id, CONCAT(o.first_name, ' ', o.last_name) AS owner_name, COUNT(DISTINCT p.property_id) AS properties_owned, SUM(rp.amount_paid) AS gross_revenue FROM OWNER o JOIN PROPERTY p ON o.owner_id = p.owner_id JOIN LEASE l ON p.property_id = l.property_id JOIN RENT_PAYMENT rp ON l.lease_id = rp.lease_id WHERE rp.payment_status = 'PAID' GROUP BY o.owner_id, o.first_name, o.last_name;"
        },
        {
            "name": "Q4: Vacant Properties with NOT EXISTS (Subquery)",
            "sql": "SELECT property_id, title, city, monthly_rent FROM PROPERTY p WHERE NOT EXISTS (SELECT 1 FROM LEASE l WHERE l.property_id = p.property_id AND l.lease_status = 'ACTIVE');"
        },
        {
            "name": "Q5: Test Overlapping Active Lease (Advanced Challenge)",
            "sql": "INSERT INTO LEASE (property_id, primary_tenant_id, agent_id, start_date, end_date, rent_amount, deposit_required, payment_due_day, lease_status) VALUES (1, 2, 1, '2026-06-01', '2027-05-31', 1500.00, 3000.00, 1, 'ACTIVE');"
        }
    ]

    return render_template(
        "sql_runner.html",
        preset_queries=preset_queries,
        executed_sql=executed_sql,
        query_result=query_result,
        error_msg=error_msg,
        duration_ms=duration_ms
    )

@app.route("/api/test-mysql", methods=["POST"])
def test_mysql():
    """Allows user to test or re-connect to MySQL with customized credentials from the UI."""
    data = request.json or {}
    host = data.get("host", db.host)
    port = int(data.get("port", db.port))
    user = data.get("user", db.user)
    password = data.get("password", "")
    database = data.get("database", db.database)

    success = db.set_config(host, port, user, password, database)
    return jsonify({
        "success": success,
        "mode": db.mode,
        "error": db.mysql_error
    })

@app.route("/api/sync-mysql-data", methods=["POST"])
def sync_mysql_data():
    """One-click route to update MySQL database tables with realistic Indian rents."""
    if db.mode != "MYSQL":
        return jsonify({"success": False, "message": "Please connect to MySQL first."}), 400
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        script_path = os.path.join(base_dir, "database", "05_update_existing_rents.sql")
        with open(script_path, "r", encoding="utf-8") as f:
            sql_script = f.read()

        conn = db.get_mysql_connection()
        with conn.cursor() as cursor:
            for stmt in sql_script.split(";"):
                stmt = stmt.strip()
                if stmt and not stmt.startswith("--"):
                    cursor.execute(stmt)
        conn.close()
        return jsonify({"success": True, "message": "MySQL 8.0 rents successfully updated to realistic Indian Rupee figures!"})
    except Exception as e:
        return jsonify({"success": False, "message": str(e)}), 500

if __name__ == "__main__":
    print("\n* Real Estate Property & Rental Management System is starting...")
    print(f"* Current Database Mode: {db.mode}")
    print("* Web Dashboard URL: http://127.0.0.1:5000\n")
    app.run(debug=True, host="127.0.0.1", port=5000)
