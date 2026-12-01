import sys
import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    # 16:9 widescreen format
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Palette
    NAVY = RGBColor(15, 23, 42)       # Slate 900
    PRIMARY = RGBColor(37, 99, 235)   # Blue 600
    DARK_BLUE = RGBColor(30, 58, 138) # Blue 900
    ACCENT = RGBColor(14, 165, 233)   # Sky 500
    GRAY_TEXT = RGBColor(100, 116, 139) # Slate 500
    DARK_TEXT = RGBColor(30, 41, 59)  # Slate 800
    WHITE = RGBColor(255, 255, 255)
    LIGHT_BG = RGBColor(248, 250, 252) # Slate 50
    CARD_BORDER = RGBColor(226, 232, 240)

    blank_layout = prs.slide_layouts[6]

    def add_header(slide, title_text, category="DBMS MINI-PROJECT / INTERNAL EXAM"):
        # Header banner shape
        banner = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.5), Inches(11.733), Inches(1.1))
        banner.fill.solid()
        banner.fill.fore_color.rgb = WHITE
        banner.line.color.rgb = CARD_BORDER
        banner.line.width = Pt(1)

        tf = banner.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.3)
        tf.margin_top = Inches(0.15)
        
        p0 = tf.paragraphs[0]
        p0.text = category.upper()
        p0.font.size = Pt(11)
        p0.font.bold = True
        p0.font.color.rgb = PRIMARY

        p1 = tf.add_paragraph()
        p1.text = title_text
        p1.font.size = Pt(22)
        p1.font.bold = True
        p1.font.color.rgb = NAVY

    # =========================================================================
    # SLIDE 1: TITLE SLIDE
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    bg1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg1.fill.solid()
    bg1.fill.fore_color.rgb = NAVY
    bg1.line.fill.background()

    # Title Card
    t_box = s1.shapes.add_textbox(Inches(1.0), Inches(1.5), Inches(11.333), Inches(4.5))
    tf1 = t_box.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "DATABASE MANAGEMENT SYSTEMS &bull; INTERNAL EXAM"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    p = tf1.add_paragraph()
    p.text = "Project 15: Real Estate Property &\nRental Management System"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.space_after = Pt(20)

    p = tf1.add_paragraph()
    p.text = "A full-stack relational database application enforcing ACID consistency, multi-table lease validation, and automated rental workflows."
    p.font.size = Pt(16)
    p.font.color.rgb = RGBColor(203, 213, 225)
    p.space_after = Pt(36)

    # Metadata cards on title slide
    meta = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(5.2), Inches(11.333), Inches(1.4))
    meta.fill.solid()
    meta.fill.fore_color.rgb = RGBColor(30, 41, 59)
    meta.line.color.rgb = RGBColor(51, 65, 85)
    
    mtf = meta.text_frame
    mtf.word_wrap = True
    mtf.margin_left = Inches(0.4)
    mtf.margin_top = Inches(0.25)
    
    mp1 = mtf.paragraphs[0]
    mp1.text = "SUBMITTED BY: SAHIL ATHAR   |   PROJECT LEAD & DEVELOPER"
    mp1.font.bold = True
    mp1.font.size = Pt(15)
    mp1.font.color.rgb = WHITE

    mp2 = mtf.add_paragraph()
    mp2.text = "Database Engine: MySQL 8.0 (InnoDB)  &bull;  Backend: Python (Flask)  &bull;  Frontend: TailwindCSS & Chart.js"
    mp2.font.size = Pt(13)
    mp2.font.color.rgb = RGBColor(148, 163, 184)

    # =========================================================================
    # SLIDE 2: PROBLEM STATEMENT & OBJECTIVES
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, "Problem Statement & Project Objectives")

    # 3 Cards Layout
    card_data_s2 = [
        ("The Industry Problem", 
         ["Manual real estate tracking causes data duplication and lease collisions.",
          "Overlapping active agreements for the same unit lead to tenant disputes.",
          "Lack of automated overdue tracking and security deposit escrow management.",
          "Inconsistent state synchronization between payments, deposits, and unit status."],
         PRIMARY),
        ("Core Objectives",
         ["Design a 3NF normalized schema across 13 strongly-typed tables.",
          "Implement MySQL triggers to strictly prevent overlapping active leases.",
          "Build transactional stored procedures ensuring ACID properties.",
          "Provide an interactive dashboard with real-time Indian city metrics."],
         DARK_BLUE),
        ("Target Scope",
         ["Properties across Indian metros (Mumbai, Delhi, Bengaluru, Lucknow, etc.).",
          "Complete lifecycle: Listing &rarr; Lease &rarr; Payments &rarr; Maintenance.",
          "Analytical reporting for owner-wise net income and city-wise occupancy.",
          "Live SQL Viva Testbench for instant query demonstration."],
         ACCENT)
    ]

    for i, (title, points, color) in enumerate(card_data_s2):
        card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i * 4.0), Inches(1.9), Inches(3.7), Inches(5.0))
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = CARD_BORDER
        card.line.width = Pt(1.5)

        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = Inches(0.3)
        ctf.margin_right = Inches(0.3)
        ctf.margin_top = Inches(0.3)

        cp = ctf.paragraphs[0]
        cp.text = title
        cp.font.bold = True
        cp.font.size = Pt(18)
        cp.font.color.rgb = color
        cp.space_after = Pt(16)

        for pt in points:
            pp = ctf.add_paragraph()
            pp.text = "• " + pt
            pp.font.size = Pt(13)
            pp.font.color.rgb = DARK_TEXT
            pp.space_after = Pt(12)

    # =========================================================================
    # SLIDE 3: RELATIONAL SCHEMA (13 TABLES)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, "Relational Schema: 13 Tables Architecture")

    categories = [
        ("1. Core Asset Entities", ["PROPERTY_TYPE (Category lookup)", "OWNER (Landlords & PAN info)", "AGENT (Managing broker & commission)", "PROPERTY (Units, BHK, Address, Rent)"], PRIMARY),
        ("2. Tenancy & Agreements", ["TENANT (Applicant profiles & employment)", "PROPERTY_LISTING (Public marketing ads)", "LEASE (Rental agreements & duration)", "LEASE_PARTY (Co-signers & occupants)"], DARK_BLUE),
        ("3. Financial Escrow Ledger", ["RENT_PAYMENT (Monthly installments & UPI)", "SECURITY_DEPOSIT (Advance escrow & refund)", "Maintains financial audit trails", "Guarantees payment status consistency"], PRIMARY),
        ("4. Operations & Auditing", ["MAINTENANCE_REQUEST (Work orders & costs)", "INSPECTION (Condition audit logs)", "PROPERTY_DOCUMENT (Deeds, insurance)", "Historical tenancy records"], DARK_BLUE),
    ]

    for i, (cat_title, tbls, ccolor) in enumerate(categories):
        x = Inches(0.8 + (i % 2) * 5.95)
        y = Inches(1.9 + (i // 2) * 2.55)
        cbox = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(5.75), Inches(2.35))
        cbox.fill.solid()
        cbox.fill.fore_color.rgb = WHITE
        cbox.line.color.rgb = CARD_BORDER
        
        ctf = cbox.text_frame
        ctf.word_wrap = True
        ctf.margin_left = Inches(0.3)
        ctf.margin_top = Inches(0.2)

        tp = ctf.paragraphs[0]
        tp.text = cat_title
        tp.font.bold = True
        tp.font.size = Pt(16)
        tp.font.color.rgb = ccolor
        tp.space_after = Pt(10)

        for tb in tbls:
            tp2 = ctf.add_paragraph()
            tp2.text = "✔  " + tb
            tp2.font.size = Pt(12)
            tp2.font.color.rgb = DARK_TEXT
            tp2.space_after = Pt(4)

    # =========================================================================
    # SLIDE 4: DATABASE RELATIONSHIPS & CONSTRAINTS
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, "Entity Relationships & Integrity Constraints")

    # Left Column: Relationships
    r_card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.9), Inches(5.7), Inches(5.0))
    r_card.fill.solid()
    r_card.fill.fore_color.rgb = WHITE
    r_card.line.color.rgb = CARD_BORDER
    
    rtf = r_card.text_frame
    rtf.word_wrap = True
    rtf.margin_left = Inches(0.35)
    rtf.margin_top = Inches(0.3)

    rp0 = rtf.paragraphs[0]
    rp0.text = "Entity Cardinalities (ER Model)"
    rp0.font.bold = True
    rp0.font.size = Pt(18)
    rp0.font.color.rgb = PRIMARY
    rp0.space_after = Pt(14)

    r_items = [
        "1:N (Owner to Property): One owner can own multiple properties.",
        "1:N (Property to Leases): A property has historical & active leases.",
        "1:1 (Lease to Security Deposit): Exactly one escrow record per lease.",
        "M:N (Lease to Tenant): Resolved via LEASE_PARTY associative entity to allow co-signers, primary occupants, and guarantors.",
        "1:N (Lease to Rent Payments): Multiple monthly installments linked to a single rental agreement."
    ]
    for rit in r_items:
        rp = rtf.add_paragraph()
        rp.text = "• " + rit
        rp.font.size = Pt(12)
        rp.font.color.rgb = DARK_TEXT
        rp.space_after = Pt(10)

    # Right Column: Constraints
    c_card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.9), Inches(5.7), Inches(5.0))
    c_card.fill.solid()
    c_card.fill.fore_color.rgb = WHITE
    c_card.line.color.rgb = CARD_BORDER
    
    ctf2 = c_card.text_frame
    ctf2.word_wrap = True
    ctf2.margin_left = Inches(0.35)
    ctf2.margin_top = Inches(0.3)

    cp0 = ctf2.paragraphs[0]
    cp0.text = "Syllabus Constraints Enforced"
    cp0.font.bold = True
    cp0.font.size = Pt(18)
    cp0.font.color.rgb = DARK_BLUE
    cp0.space_after = Pt(14)

    c_items = [
        "PRIMARY KEY: Surrogate auto-increment keys for rapid B-Tree lookups.",
        "FOREIGN KEY RESTRICT: Applied on OWNER deletion to prevent orphaned property records.",
        "CHECK CONSTRAINTS: Ensures monthly_rent > 0 and end_date > start_date.",
        "UNIQUE CONSTRAINTS: Enforced on Tenant & Owner email addresses and license numbers.",
        "B-TREE INDEXES: Composite index on (property_id, start_date, end_date, lease_status) to optimize overlap verification."
    ]
    for cit in c_items:
        cp = ctf2.add_paragraph()
        cp.text = "• " + cit
        cp.font.size = Pt(12)
        cp.font.color.rgb = DARK_TEXT
        cp.space_after = Pt(10)

    # =========================================================================
    # SLIDE 5: ADVANCED CHALLENGE (OVERLAPPING LEASE PREVENTION)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, "Advanced Challenge: Overlapping Lease Prevention Trigger")

    # Math Box
    m_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.9), Inches(11.733), Inches(1.3))
    m_box.fill.solid()
    m_box.fill.fore_color.rgb = RGBColor(238, 242, 255) # Indigo 50
    m_box.line.color.rgb = PRIMARY
    
    mtf = m_box.text_frame
    mtf.margin_left = Inches(0.4)
    mtf.margin_top = Inches(0.15)
    mp1 = mtf.paragraphs[0]
    mp1.text = "Mathematical Overlap Test Condition"
    mp1.font.bold = True
    mp1.font.size = Pt(14)
    mp1.font.color.rgb = PRIMARY

    mp2 = mtf.add_paragraph()
    mp2.text = "Two active leases intersect if and only if:  (New_Start <= Existing_End) AND (New_End >= Existing_Start)"
    mp2.font.bold = True
    mp2.font.size = Pt(16)
    mp2.font.color.rgb = NAVY

    # Left: Trigger Code Explanation
    left_trg = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.4), Inches(6.0), Inches(3.5))
    left_trg.fill.solid()
    left_trg.fill.fore_color.rgb = NAVY
    left_trg.line.fill.background()

    ltf = left_trg.text_frame
    ltf.margin_left = Inches(0.3)
    ltf.margin_top = Inches(0.2)
    lp = ltf.paragraphs[0]
    lp.text = "MySQL Trigger Implementation"
    lp.font.bold = True
    lp.font.size = Pt(14)
    lp.font.color.rgb = ACCENT
    lp.space_after = Pt(8)

    code_text = (
        "CREATE TRIGGER trg_prevent_overlapping_leases_insert\n"
        "BEFORE INSERT ON LEASE FOR EACH ROW\n"
        "BEGIN\n"
        "  SELECT COUNT(*) INTO v_count FROM LEASE\n"
        "  WHERE property_id = NEW.property_id\n"
        "    AND lease_status = 'ACTIVE'\n"
        "    AND (NEW.start_date <= end_date AND\n"
        "         NEW.end_date >= start_date);\n"
        "  IF v_count > 0 THEN\n"
        "    SIGNAL SQLSTATE '45000'\n"
        "    SET MESSAGE_TEXT = 'INTEGRITY ERROR: Overlap!';\n"
        "  END IF;\n"
        "END;"
    )
    lp2 = ltf.add_paragraph()
    lp2.text = code_text
    lp2.font.size = Pt(11)
    lp2.font.color.rgb = RGBColor(226, 232, 240)

    # Right: How it Works & Viva Point
    right_box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(3.4), Inches(5.433), Inches(3.5))
    right_box.fill.solid()
    right_box.fill.fore_color.rgb = WHITE
    right_box.line.color.rgb = CARD_BORDER
    
    rtf2 = right_box.text_frame
    rtf2.margin_left = Inches(0.35)
    rtf2.margin_top = Inches(0.25)
    
    rp1 = rtf2.paragraphs[0]
    rp1.text = "How It Solves the Challenge"
    rp1.font.bold = True
    rp1.font.size = Pt(16)
    rp1.font.color.rgb = DARK_BLUE
    rp1.space_after = Pt(12)

    r_pts = [
        "Enforced directly at Database Engine level: Even if someone tries inserting via Workbench or API, MySQL immediately aborts.",
        "Raises SQLSTATE '45000' (Standard ANSI user-defined exception).",
        "Consistent status updates: Synchronized with AFTER INSERT trigger to automatically mark PROPERTY as 'OCCUPIED'.",
        "Interactive UI Demonstration: Trying to lease Property #1 with overlapping dates shows an instant red error banner in the app!"
    ]
    for rpt in r_pts:
        p = rtf2.add_paragraph()
        p.text = "✔ " + rpt
        p.font.size = Pt(12)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(8)

    # =========================================================================
    # SLIDE 6: STORED PROCEDURES & ACID TRANSACTIONS
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, "PL/SQL Stored Procedures & ACID Transactions")

    acid_items = [
        ("Atomicity", "All steps in `sp_create_lease_transaction` (Lease insert, primary party assignment, deposit escrow creation, first rent bill) commit together or rollback completely.", PRIMARY),
        ("Consistency", "Triggers and foreign key constraints are evaluated within the transaction. No invalid state can persist.", DARK_BLUE),
        ("Isolation", "`SELECT ... FOR UPDATE` row-locking prevents concurrent race conditions on the target property unit.", PRIMARY),
        ("Durability", "Committed transactions are recorded permanently in InnoDB transaction redo logs.", DARK_BLUE),
    ]

    for i, (title, desc, color) in enumerate(acid_items):
        abox = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i * 2.95), Inches(1.9), Inches(2.75), Inches(5.0))
        abox.fill.solid()
        abox.fill.fore_color.rgb = WHITE
        abox.line.color.rgb = CARD_BORDER
        abox.line.width = Pt(1.5)

        atf = abox.text_frame
        atf.word_wrap = True
        atf.margin_left = Inches(0.25)
        atf.margin_right = Inches(0.25)
        atf.margin_top = Inches(0.3)

        ap = atf.paragraphs[0]
        ap.text = title
        ap.font.bold = True
        ap.font.size = Pt(18)
        ap.font.color.rgb = color
        ap.space_after = Pt(14)

        ap2 = atf.add_paragraph()
        ap2.text = desc
        ap2.font.size = Pt(13)
        ap2.font.color.rgb = DARK_TEXT
        ap2.space_after = Pt(12)

    # =========================================================================
    # SLIDE 7: WORKING WEB DASHBOARD & LIVE DEMO
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, "Interactive Web Dashboard & Live SQL Runner")

    # Feature Grid
    feat_data = [
        ("Modern Real Estate UI", "Matches enterprise Dribbble Propio design with live metrics (₹22,000 Overdue, ₹1,25,000 Upcoming, Revenue vs Expenses).", PRIMARY),
        ("Realistic Indian Datasets", "Indian cities (Mumbai, Delhi, Bengaluru, Lucknow, Gurugram) with real market rents and authentic tenants/owners.", DARK_BLUE),
        ("Built-in SQL Viva Runner", "Interactive SQL Console right inside the app to execute multi-table joins, date diffs, aggregations, and window functions live.", PRIMARY),
        ("Dual-Mode Engine", "Seamlessly connects directly to MySQL 8.0 on Port 3306, with zero-crash SQLite demo fallback.", DARK_BLUE),
    ]

    for i, (title, desc, col) in enumerate(feat_data):
        x = Inches(0.8 + (i % 2) * 5.95)
        y = Inches(1.9 + (i // 2) * 2.55)
        fbox = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(5.75), Inches(2.35))
        fbox.fill.solid()
        fbox.fill.fore_color.rgb = WHITE
        fbox.line.color.rgb = CARD_BORDER
        
        ftf = fbox.text_frame
        ftf.word_wrap = True
        ftf.margin_left = Inches(0.3)
        ftf.margin_top = Inches(0.25)

        fp1 = ftf.paragraphs[0]
        fp1.text = title
        fp1.font.bold = True
        fp1.font.size = Pt(17)
        fp1.font.color.rgb = col
        fp1.space_after = Pt(10)

        fp2 = ftf.add_paragraph()
        fp2.text = desc
        fp2.font.size = Pt(13)
        fp2.font.color.rgb = DARK_TEXT

    # =========================================================================
    # SLIDE 8: CONCLUSION & KEY TAKEAWAYS
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    bg8 = s8.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
    bg8.fill.solid()
    bg8.fill.fore_color.rgb = NAVY
    bg8.line.fill.background()

    c_box = s8.shapes.add_textbox(Inches(1.5), Inches(1.5), Inches(10.333), Inches(4.5))
    ctf8 = c_box.text_frame
    ctf8.word_wrap = True

    p = ctf8.paragraphs[0]
    p.text = "PROJECT SUMMARY & VIVA CONCLUSION"
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = ACCENT

    p = ctf8.add_paragraph()
    p.text = "Full Compliance with DBMS Syllabus"
    p.font.size = Pt(38)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.space_after = Pt(20)

    takeaways = [
        "13-Table Normalized Relational Architecture (3NF/BCNF).",
        "100% Solved Advanced Challenge: Prevented overlapping active leases using MySQL Triggers.",
        "ACID Stored Procedures with Exception Handling & Rollback capabilities.",
        "Full-Stack Integration: Live responsive dashboard communicating with MySQL 8.0.",
        "Ready for Live Demonstration & Viva Examination."
    ]
    for tk in takeaways:
        p = ctf8.add_paragraph()
        p.text = "✔  " + tk
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(226, 232, 240)
        p.space_after = Pt(8)

    p_end = ctf8.add_paragraph()
    p_end.text = "\nThank You!  —  Sahil Athar (Project Lead)"
    p_end.font.size = Pt(20)
    p_end.font.bold = True
    p_end.font.color.rgb = ACCENT

    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Project_Presentation_Sahil_Athar.pptx")
    prs.save(output_path)
    print(f"SUCCESS: PowerPoint saved to {output_path}")

if __name__ == "__main__":
    create_presentation()
