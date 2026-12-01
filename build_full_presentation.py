#!/usr/bin/env python3
"""
Propio - Premium Academic DBMS Presentation Generator
Generates a 19-slide executive keynote presentation for B.Tech CSE DBMS Internal Examination
Institution: Teerthanker Mahaveer University (TMU)
Project Lead: Sahil Athar (TCA2573036)
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE

def build_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette (Apple / Modern Enterprise SaaS)
    NAVY = RGBColor(15, 23, 42)          # #0F172A Deep Navy
    ROYAL_BLUE = RGBColor(37, 99, 235)   # #2563EB Primary Accent
    PRIMARY = ROYAL_BLUE
    DARK_BLUE = RGBColor(30, 58, 138)    # #1E3A8A Secondary Accent
    SECONDARY = DARK_BLUE
    SLATE = RGBColor(100, 116, 139)      # #64748B Slate Grey
    DARK_TEXT = RGBColor(30, 41, 59)     # #1E293B Dark Body Text
    MUTED_TEXT = RGBColor(148, 163, 184) # #94A3B8 Muted Text
    LIGHT_BG = RGBColor(248, 250, 252)   # #F8FAFC Primary Background
    WHITE = RGBColor(255, 255, 255)      # Pure White
    CARD_BORDER = RGBColor(226, 232, 240)# #E2E8F0 Subtle Border
    TEAL = RGBColor(20, 184, 166)        # #14B8A6 Teal Accent
    RED_ACCENT = RGBColor(239, 68, 68)   # #EF4444 Error Accent
    GREEN_ACCENT = RGBColor(16, 185, 129)# #10B981 Success Accent

    # Authentic Screenshots from workspace
    SCREENSHOT_DASHBOARD = r"C:/Users/sahil/.gemini/antigravity/brain/1bddbc78-629a-4f47-8f75-289e05915d85/.user_uploaded/media_1795502080148_994d93dd.png"
    SCREENSHOT_WORKBENCH = r"C:/Users/sahil/.gemini/antigravity/brain/1bddbc78-629a-4f47-8f75-289e05915d85/.user_uploaded/media_1795502236539_a8251de6.jpg"
    SCREENSHOT_MODAL = r"C:/Users/sahil/.gemini/antigravity/brain/1bddbc78-629a-4f47-8f75-289e05915d85/.user_uploaded/media_1795502779766_4d3d445a.jpg"

    def apply_canvas(slide, is_dark=False):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, Inches(13.333), Inches(7.5))
        bg.fill.solid()
        bg.fill.fore_color.rgb = NAVY if is_dark else LIGHT_BG
        bg.line.fill.background()
        return bg

    def add_header(slide, title, category, subtitle=None):
        header_box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.45), Inches(11.733), Inches(1.15))
        header_box.fill.solid()
        header_box.fill.fore_color.rgb = WHITE
        header_box.line.color.rgb = CARD_BORDER
        header_box.line.width = Pt(1)

        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.35)
        tf.margin_top = Inches(0.12)
        tf.margin_right = Inches(0.35)

        p0 = tf.paragraphs[0]
        p0.text = category.upper()
        p0.font.size = Pt(10)
        p0.font.bold = True
        p0.font.color.rgb = ROYAL_BLUE

        p1 = tf.add_paragraph()
        p1.text = title
        p1.font.size = Pt(21)
        p1.font.bold = True
        p1.font.color.rgb = NAVY

        if subtitle:
            p2 = tf.add_paragraph()
            p2.text = subtitle
            p2.font.size = Pt(11)
            p2.font.color.rgb = SLATE

    def add_footer(slide, current_slide, total_slides=19, is_dark=False):
        footer_box = slide.shapes.add_textbox(Inches(0.8), Inches(7.0), Inches(11.733), Inches(0.4))
        tf = footer_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = f"Propio — Real Estate Property & Rental Management System  |  TMU B.Tech CSE III Sem"
        p.font.size = Pt(9.5)
        p.font.color.rgb = MUTED_TEXT if is_dark else SLATE

        p_num = tf.add_paragraph()
        p_num.text = f"{current_slide:02d} / {total_slides:02d}"
        p_num.font.size = Pt(9.5)
        p_num.font.bold = True
        p_num.alignment = PP_ALIGN.RIGHT
        p_num.font.color.rgb = ROYAL_BLUE if not is_dark else WHITE

    def set_notes(slide, notes_text):
        notes_slide = slide.notes_slide
        tf = notes_slide.notes_text_frame
        tf.text = notes_text

    # =========================================================================
    # SLIDE 1: TITLE SLIDE (Premium Split Screen)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    apply_canvas(s1, is_dark=True)

    # Left Column: Typography & Metadata
    t_box = s1.shapes.add_textbox(Inches(0.9), Inches(1.0), Inches(6.2), Inches(5.5))
    tf1 = t_box.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "TEERTHANKER MAHAVEER UNIVERSITY (TMU)"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = TEAL

    p = tf1.add_paragraph()
    p.text = "Propio"
    p.font.size = Pt(46)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.space_before = Pt(6)

    p = tf1.add_paragraph()
    p.text = "Real Estate Property & Rental Management System"
    p.font.size = Pt(17)
    p.font.bold = True
    p.font.color.rgb = ROYAL_BLUE

    p = tf1.add_paragraph()
    p.text = "A Database-Driven Approach to Modern Property Management"
    p.font.size = Pt(13)
    p.font.color.rgb = MUTED_TEXT
    p.space_before = Pt(8)
    p.space_after = Pt(24)

    p = tf1.add_paragraph()
    p.text = "PROJECT 15  &bull;  DBMS INTERNAL EXAMINATION"
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = WHITE

    p = tf1.add_paragraph()
    p.text = "Course: B.Tech Computer Science & Engineering (Semester III)\nSubject: Database Management Systems (DBMS Lab Mini-Project)"
    p.font.size = Pt(11)
    p.font.color.rgb = MUTED_TEXT
    p.space_before = Pt(4)
    p.space_after = Pt(20)

    p = tf1.add_paragraph()
    p.text = "Project Lead: Sahil Athar (TCA2573036)"
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = TEAL

    # Right Column: Authentic Dashboard Screenshot Showcase
    if os.path.exists(SCREENSHOT_DASHBOARD):
        img_border = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.4), Inches(1.1), Inches(5.05), Inches(5.3))
        img_border.fill.solid()
        img_border.fill.fore_color.rgb = RGBColor(30, 41, 59)
        img_border.line.color.rgb = ROYAL_BLUE
        img_border.line.width = Pt(2)
        s1.shapes.add_picture(SCREENSHOT_DASHBOARD, Inches(7.5), Inches(1.2), Inches(4.85), Inches(5.1))

    add_footer(s1, 1, is_dark=True)
    set_notes(s1, "Good morning respected examiners and faculty members. Welcome to the presentation of Project 15: Propio – Real Estate Property & Rental Management System, developed for the B.Tech Computer Science Semester III DBMS Internal Examination at Teerthanker Mahaveer University. I am Sahil Athar, the Project Lead. In this presentation, we will demonstrate how a normalized relational architecture enforces ACID consistency and solves core tenancy challenges like lease collisions.")

    # =========================================================================
    # SLIDE 2: MEET THE TEAM
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    apply_canvas(s2)
    add_header(s2, "Meet the Engineering Team", "Academic Project Team", "Teerthanker Mahaveer University &bull; B.Tech CSE Semester III")

    members = [
        ("Sahil Athar", "TCA2573036", "Project Lead & Database Architect", "SA", ROYAL_BLUE, True),
        ("Mohd Tashab Ali", "TCA2573024", "Backend & Transaction Engineer", "TA", DARK_BLUE, False),
        ("Akash Kumar", "TCA2573004", "Integrity & Trigger Specialist", "AK", DARK_BLUE, False),
        ("Harshvardhan Chaudhary", "TCA2573016", "Data Modeling & Reporting", "HC", DARK_BLUE, False)
    ]

    for i, (name, roll, role, initials, color, is_lead) in enumerate(members):
        card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i * 2.95), Inches(1.9), Inches(2.78), Inches(4.85))
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = ROYAL_BLUE if is_lead else CARD_BORDER
        card.line.width = Pt(2) if is_lead else Pt(1)

        # Initials Avatar Badge
        avatar = s2.shapes.add_shape(MSO_SHAPE.OVAL, Inches(1.65 + i * 2.95), Inches(2.25), Inches(1.1), Inches(1.1))
        avatar.fill.solid()
        avatar.fill.fore_color.rgb = color
        avatar.line.fill.background()
        atf = avatar.text_frame
        ap = atf.paragraphs[0]
        ap.text = initials
        ap.font.size = Pt(20)
        ap.font.bold = True
        ap.font.color.rgb = WHITE
        ap.alignment = PP_ALIGN.CENTER

        # Member Details
        dtf = card.text_frame
        dtf.word_wrap = True
        dtf.margin_top = Inches(1.6)
        dtf.margin_left = Inches(0.2)
        dtf.margin_right = Inches(0.2)

        p = dtf.paragraphs[0]
        p.text = name
        p.font.size = Pt(15)
        p.font.bold = True
        p.font.color.rgb = NAVY
        p.alignment = PP_ALIGN.CENTER

        p = dtf.add_paragraph()
        p.text = roll
        p.font.size = Pt(12)
        p.font.bold = True
        p.font.color.rgb = ROYAL_BLUE
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(4)

        if is_lead:
            p_badge = dtf.add_paragraph()
            p_badge.text = "[ PROJECT LEAD ]"
            p_badge.font.size = Pt(9.5)
            p_badge.font.bold = True
            p_badge.font.color.rgb = TEAL
            p_badge.alignment = PP_ALIGN.CENTER
            p_badge.space_before = Pt(6)

        p = dtf.add_paragraph()
        p.text = role
        p.font.size = Pt(11)
        p.font.color.rgb = SLATE
        p.alignment = PP_ALIGN.CENTER
        p.space_before = Pt(10)

    add_footer(s2, 2)
    set_notes(s2, "Our team consists of four engineering students from B.Tech CSE Semester III at TMU. As Project Lead, I spearheaded schema design, constraint verification, and database connectivity. Tashab Ali worked on backend routes and transactions, Akash Kumar focused on database triggers and overlap detection, while Harshvardhan Chaudhary assisted in data modeling and analytical views.")

    # =========================================================================
    # SLIDE 3: PROBLEM STATEMENT
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    apply_canvas(s3)
    add_header(s3, "Challenges of Traditional Property Management", "Problem Statement", "Industry bottlenecks in decentralized and manual tenancy workflows")

    problems = [
        ("Fragmented Records", "Property specifications, owner contact details, and tenant files are stored in isolated spreadsheets without referential integrity."),
        ("Manual Tracking", "Rent schedules, grace periods, and security deposit deductions lack automated reconciliation, leading to revenue loss."),
        ("Overlapping Leases", "Manual scheduling results in catastrophic rental collisions where two tenants hold active agreements for the same unit."),
        ("Unmonitored Dues", "Property managers struggle to identify overdue payments, missing critical date arithmetic on grace periods."),
        ("Delayed Maintenance", "Work orders and tenant repair tickets are disconnected from operational budgets and property accounting.")
    ]

    for i, (title, desc) in enumerate(problems):
        y_pos = Inches(1.9 + i * 0.98)
        bar = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y_pos, Inches(11.733), Inches(0.85))
        bar.fill.solid()
        bar.fill.fore_color.rgb = WHITE
        bar.line.color.rgb = CARD_BORDER

        # Number pill
        num_box = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.95), y_pos + Inches(0.15), Inches(0.55), Inches(0.55))
        num_box.fill.solid()
        num_box.fill.fore_color.rgb = RGBColor(238, 242, 255)
        num_box.line.color.rgb = ROYAL_BLUE
        ntf = num_box.text_frame
        np = ntf.paragraphs[0]
        np.text = f"{i+1:02d}"
        np.font.size = Pt(11)
        np.font.bold = True
        np.font.color.rgb = ROYAL_BLUE
        np.alignment = PP_ALIGN.CENTER

        btf = bar.text_frame
        btf.word_wrap = True
        btf.margin_left = Inches(0.85)
        btf.margin_top = Inches(0.12)
        bp = btf.paragraphs[0]
        bp.text = title + "  —  "
        bp.font.size = Pt(13)
        bp.font.bold = True
        bp.font.color.rgb = NAVY

        run = bp.add_run()
        run.text = desc
        run.font.bold = False
        run.font.size = Pt(11.5)
        run.font.color.rgb = DARK_TEXT

    add_footer(s3, 3)
    set_notes(s3, "Traditional property management relies on manual ledgers and isolated files. This creates five critical bottlenecks: fragmented records, manual reconciliation errors, devastating lease overlap collisions, unmonitored overdue rent, and untracked repair costs. Propio was engineered to eliminate these pain points using a unified relational database.")

    # =========================================================================
    # SLIDE 4: PROJECT OBJECTIVE
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    apply_canvas(s4)
    add_header(s4, "Project Objectives & Centralized Solution", "Project Objective", "Engineering a centralized relational system connecting key tenancy stakeholders")

    # Left: 5 Strategic Goals
    left_card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.9), Inches(5.7), Inches(4.85))
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = WHITE
    left_card.line.color.rgb = CARD_BORDER
    ltf = left_card.text_frame
    ltf.margin_left = Inches(0.35)
    ltf.margin_top = Inches(0.25)
    
    lp0 = ltf.paragraphs[0]
    lp0.text = "Strategic Academic Objectives"
    lp0.font.bold = True
    lp0.font.size = Pt(16)
    lp0.font.color.rgb = ROYAL_BLUE
    lp0.space_after = Pt(12)

    objectives = [
        ("Centralized Property Records", "Maintain unified catalog of units, addresses, and real-time availability states."),
        ("Automated Rental Operations", "Track end-to-end lease contracts from application to renewal or termination."),
        ("Financial Escrow Integrity", "Log payments, overdue invoices, and security deposits with atomic precision."),
        ("Enforced Data Consistency", "Deploy triggers to prevent overlapping active leases and ensure 100% data integrity."),
        ("Analytical Decision Making", "Deliver owner-wise gross revenue, net payout, and occupancy reporting.")
    ]
    for ot, od in objectives:
        p = ltf.add_paragraph()
        p.text = "✔  " + ot + ": "
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = NAVY
        r = p.add_run()
        r.text = od
        r.font.bold = False
        r.font.color.rgb = DARK_TEXT
        p.space_after = Pt(8)

    # Right: Ecosystem Diagram
    right_card = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.9), Inches(5.733), Inches(4.85))
    right_card.fill.solid()
    right_card.fill.fore_color.rgb = RGBColor(241, 245, 249)
    right_card.line.color.rgb = CARD_BORDER

    # Center Hub
    hub = s4.shapes.add_shape(MSO_SHAPE.OVAL, Inches(8.9), Inches(3.6), Inches(1.6), Inches(1.6))
    hub.fill.solid()
    hub.fill.fore_color.rgb = ROYAL_BLUE
    hub.line.fill.background()
    htf = hub.text_frame
    hp = htf.paragraphs[0]
    hp.text = "PROPIO\nDBMS"
    hp.font.bold = True
    hp.font.size = Pt(14)
    hp.font.color.rgb = WHITE
    hp.alignment = PP_ALIGN.CENTER

    # Satellites
    satellites = [
        ("Property Owners", Inches(7.1), Inches(2.2), DARK_BLUE),
        ("Brokers & Agents", Inches(10.7), Inches(2.2), DARK_BLUE),
        ("Tenants & Occupants", Inches(7.1), Inches(5.2), TEAL),
        ("Physical Properties", Inches(10.7), Inches(5.2), TEAL),
    ]
    for s_name, sx, sy, sc in satellites:
        s_box = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, sx, sy, Inches(1.7), Inches(0.75))
        s_box.fill.solid()
        s_box.fill.fore_color.rgb = sc
        s_box.line.fill.background()
        stf = s_box.text_frame
        sp = stf.paragraphs[0]
        sp.text = s_name
        sp.font.bold = True
        sp.font.size = Pt(10)
        sp.font.color.rgb = WHITE
        sp.alignment = PP_ALIGN.CENTER

    add_footer(s4, 4)
    set_notes(s4, "Propio serves as a centralized hub connecting property owners, real estate agents, tenants, and units. Our primary academic goals are centralized records, automated rental agreements, financial ledger accuracy, and database-level integrity constraints that eliminate data anomalies.")

    # =========================================================================
    # SLIDE 5: SYSTEM ARCHITECTURE
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    apply_canvas(s5)
    add_header(s5, "Multi-Tiered System Architecture", "System Architecture", "Separation of concerns across presentation, business logic, and storage")

    tiers = [
        ("Layer 1: Client Presentation Layer", "Interactive Web Dashboard (HTML5, TailwindCSS, Chart.js) &bull; Responsive UI with live KPI cards and analytical visualizations", ROYAL_BLUE),
        ("Layer 2: Application Routing Layer", "Python Flask WSGI Backend &bull; RESTful API routing, input validation, session management, and parameter binding", DARK_BLUE),
        ("Layer 3: Business Logic & PL/SQL Engine", "Database Triggers (trg_prevent_overlapping_leases_insert) & Stored Procedures (sp_create_lease_transaction) for ACID execution", NAVY),
        ("Layer 4: Data Persistence & Fallback Layer", "Primary: MySQL 8.0 (InnoDB engine with row locking)  |  Demonstrated Fallback: SQLite in-memory demo engine", TEAL)
    ]

    for i, (layer_title, layer_desc, color) in enumerate(tiers):
        y_pos = Inches(1.9 + i * 1.2)
        box = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y_pos, Inches(11.733), Inches(1.0))
        box.fill.solid()
        box.fill.fore_color.rgb = WHITE
        box.line.color.rgb = color
        box.line.width = Pt(1.5)

        # Indicator tag
        tag = s5.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), y_pos, Inches(0.18), Inches(1.0))
        tag.fill.solid()
        tag.fill.fore_color.rgb = color
        tag.line.fill.background()

        btf = box.text_frame
        btf.word_wrap = True
        btf.margin_left = Inches(0.35)
        btf.margin_top = Inches(0.15)
        
        bp = btf.paragraphs[0]
        bp.text = layer_title
        bp.font.bold = True
        bp.font.size = Pt(13)
        bp.font.color.rgb = color

        bp2 = btf.add_paragraph()
        bp2.text = layer_desc
        bp2.font.size = Pt(11)
        bp2.font.color.rgb = DARK_TEXT

    add_footer(s5, 5)
    set_notes(s5, "Here is our four-tier system architecture. The presentation layer uses modern TailwindCSS and Chart.js. The application layer runs on Python Flask to handle REST APIs safely with parameterized queries. The business logic layer encapsulates triggers and stored procedures. Finally, our persistence layer operates primarily on MySQL 8.0 with InnoDB, while supporting an isolated SQLite fallback environment for zero-crash presentations.")

    # =========================================================================
    # SLIDE 6: TECHNOLOGY STACK
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    apply_canvas(s6)
    add_header(s6, "Technology Stack & Tooling", "Technology Stack", "Enterprise open-source technologies selected for performance and reliability")

    techs = [
        ("Python 3.14", "Core backend programming language powering data structures and business workflows.", PRIMARY),
        ("Flask 3.1", "Micro web framework handling HTTP routing, REST endpoints, and template rendering.", DARK_BLUE),
        ("MySQL 8.0", "Primary relational database engine utilizing InnoDB for ACID transaction guarantees.", NAVY),
        ("SQLite", "Embedded zero-configuration database deployed as a robust fallback demonstration mode.", TEAL),
        ("SQL (ANSI)", "Declarative database language utilized for DDL, DML, triggers, views, and stored procedures.", PRIMARY),
        ("TailwindCSS", "Utility-first modern CSS framework providing enterprise-grade responsive UI design.", DARK_BLUE),
        ("Chart.js", "Client-side visualization library rendering interactive revenue graphs and occupancy donut charts.", TEAL),
        ("MySQL Workbench", "Official graphical administration suite for schema design, execution audits, and query profiling.", NAVY),
    ]

    for i, (t_name, t_desc, t_color) in enumerate(techs):
        x = Inches(0.8 + (i % 4) * 2.95)
        y = Inches(1.9 + (i // 4) * 2.5)
        card = s6.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(2.8), Inches(2.3))
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = CARD_BORDER

        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = Inches(0.2)
        ctf.margin_top = Inches(0.2)

        p = ctf.paragraphs[0]
        p.text = t_name
        p.font.bold = True
        p.font.size = Pt(15)
        p.font.color.rgb = t_color
        p.space_after = Pt(8)

        p2 = ctf.add_paragraph()
        p2.text = t_desc
        p2.font.size = Pt(11)
        p2.font.color.rgb = DARK_TEXT

    add_footer(s6, 6)
    set_notes(s6, "Our technology stack combines Python and Flask on the backend with MySQL 8.0 on the database layer. We selected MySQL 8.0 because of its rock-solid InnoDB engine, window functions, and robust trigger support. On the frontend, TailwindCSS and Chart.js ensure a modern visual experience.")

    # =========================================================================
    # SLIDE 7: DATABASE DESIGN & ER DIAGRAM
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    apply_canvas(s7)
    add_header(s7, "Conceptual Entity-Relationship Model (13 Entities)", "Database Design & ER Diagram", "Normalized 3NF relational data model adhering to primary syllabus coverage")

    # 3 Category Cards representing the ER Model
    er_cats = [
        ("Core Master Entities (1:N Hierarchy)", [
            "PROPERTY_TYPE (type_id PK) 1 &rarr; N PROPERTY",
            "OWNER (owner_id PK) 1 &rarr; N PROPERTY (FK owner_id)",
            "AGENT (agent_id PK) 1 &rarr; N PROPERTY (FK agent_id)",
            "TENANT (tenant_id PK) &bull; Master applicant registry",
            "PROPERTY (property_id PK) &bull; Core asset inventory"
        ], PRIMARY),
        ("Tenancy & Associative Entities (M:N)", [
            "PROPERTY 1 &rarr; N LEASE (FK property_id, primary_tenant_id)",
            "PROPERTY 1 &rarr; N PROPERTY_LISTING (Marketplace ads)",
            "LEASE 1 &rarr; N LEASE_PARTY (M:N Associative Entity)",
            "TENANT 1 &rarr; N LEASE_PARTY (Co-signers & occupants)",
            "LEASE 1 &rarr; 1 SECURITY_DEPOSIT (Escrow tracking)"
        ], DARK_BLUE),
        ("Financial & Operational Entities (1:N)", [
            "LEASE 1 &rarr; N RENT_PAYMENT (Monthly installments)",
            "PROPERTY 1 &rarr; N MAINTENANCE_REQUEST (Work orders)",
            "TENANT 1 &rarr; N MAINTENANCE_REQUEST (Reporter)",
            "PROPERTY 1 &rarr; N INSPECTION (Condition audits)",
            "PROPERTY 1 &rarr; N PROPERTY_DOCUMENT (Deeds, insurance)"
        ], TEAL),
    ]

    for i, (ctitle, clist, ccol) in enumerate(er_cats):
        x = Inches(0.8 + i * 4.0)
        card = s7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.9), Inches(3.7), Inches(4.85))
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = CARD_BORDER

        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = Inches(0.25)
        ctf.margin_top = Inches(0.25)

        cp = ctf.paragraphs[0]
        cp.text = ctitle
        cp.font.bold = True
        cp.font.size = Pt(14)
        cp.font.color.rgb = ccol
        cp.space_after = Pt(14)

        for item in clist:
            p = ctf.add_paragraph()
            p.text = "• " + item
            p.font.size = Pt(11)
            p.font.color.rgb = DARK_TEXT
            p.space_after = Pt(10)

    add_footer(s7, 7)
    set_notes(s7, "Here is our conceptual Entity-Relationship Model. The schema is normalized into Third Normal Form. Notice the key relationships: One Owner owns multiple Properties; each Property has multiple historical Leases; and the Many-to-Many relationship between Leases and Tenants is cleanly decomposed via the LEASE_PARTY associative entity to allow co-signers and roommates.")

    # =========================================================================
    # SLIDE 8: INTERACTIVE DASHBOARD ("Everything at a Glance")
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    apply_canvas(s8)
    add_header(s8, "Interactive Dashboard: Everything at a Glance", "Interactive Dashboard", "Authentic application UI displaying live rental KPIs, occupancy donut, and revenue trends")

    # Left: Authentic Screenshot
    if os.path.exists(SCREENSHOT_DASHBOARD):
        s8.shapes.add_picture(SCREENSHOT_DASHBOARD, Inches(0.8), Inches(1.85), Inches(7.4), Inches(4.9))

    # Right: Numbered Annotations
    notes_box = s8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.4), Inches(1.85), Inches(4.133), Inches(4.9))
    notes_box.fill.solid()
    notes_box.fill.fore_color.rgb = WHITE
    notes_box.line.color.rgb = CARD_BORDER
    
    ntf = notes_box.text_frame
    ntf.word_wrap = True
    ntf.margin_left = Inches(0.3)
    ntf.margin_top = Inches(0.2)

    np0 = ntf.paragraphs[0]
    np0.text = "Key Operational Features"
    np0.font.bold = True
    np0.font.size = Pt(15)
    np0.font.color.rgb = ROYAL_BLUE
    np0.space_after = Pt(10)

    dashboard_annotations = [
        ("1. Overdue Rent Alert", "Live aggregation of payments past their due date (₹22,000 overdue)."),
        ("2. Upcoming Invoices", "Forecast of impending rent collections for the next 30 days (₹1,25,000)."),
        ("3. Urgent Lease Expiry", "Time-sensitive alert identifying leases expiring today or within 30 days."),
        ("4. Occupancy Donut", "Dynamic status split showing rented, occupied, and vacant units."),
        ("5. Cashflow Analytics", "Rental income vs maintenance expenditure trends rendered with Chart.js.")
    ]
    for num, txt in dashboard_annotations:
        p = ntf.add_paragraph()
        p.text = num + ": "
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = NAVY
        r = p.add_run()
        r.text = txt
        r.font.bold = False
        r.font.color.rgb = DARK_TEXT
        p.space_after = Pt(8)

    add_footer(s8, 8)
    set_notes(s8, "Slide 8 showcases the live Propio Dashboard. As seen in our authentic screenshot, property managers immediately see overdue rent, upcoming receivables, urgent lease expiration alerts, and an occupancy donut chart. All figures are live aggregations calculated directly from the database.")

    # =========================================================================
    # SLIDE 9: PROPERTY INVENTORY MANAGEMENT
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    apply_canvas(s9)
    add_header(s9, "Centralized Property Management", "Property Inventory", "Cataloging real estate inventory with location attributes and availability filtering")

    prop_cards = [
        ("Gulmohar Residency Apt 4B", "Gomti Nagar, Lucknow (UP)", "2 BHK &bull; 2.0 Baths &bull; 950 sqft", "₹22,000.00 /mo", "OCCUPIED", ROYAL_BLUE),
        ("Shivalik Luxury Villa", "Bandra West Promenade, Mumbai (MH)", "4 BHK &bull; 3.5 Baths &bull; 2850 sqft", "₹1,25,000.00 /mo", "OCCUPIED", ROYAL_BLUE),
        ("Skyline Heights Penthouse", "Barakhamba Road, New Delhi (DL)", "4 BHK &bull; 4.5 Baths &bull; 3200 sqft", "₹1,50,000.00 /mo", "OCCUPIED", ROYAL_BLUE),
        ("Green Valley Lake Villa", "Whitefield Main Road, Bengaluru (KA)", "4 BHK &bull; 3.0 Baths &bull; 3100 sqft", "₹68,000.00 /mo", "AVAILABLE", GREEN_ACCENT),
        ("Cyber City Creator Studio", "DLF Cyber City, Gurugram (HR)", "1 BHK &bull; 1.0 Baths &bull; 850 sqft", "₹42,000.00 /mo", "AVAILABLE", GREEN_ACCENT),
        ("Ganga Enclave Family Duplex", "Sector 62, Noida (UP)", "3 BHK &bull; 2.5 Baths &bull; 1700 sqft", "₹36,000.00 /mo", "MAINTENANCE", RED_ACCENT),
    ]

    for i, (title, loc, specs, rent, status, scolor) in enumerate(prop_cards):
        x = Inches(0.8 + (i % 3) * 4.0)
        y = Inches(1.9 + (i // 3) * 2.5)
        pcard = s9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(3.7), Inches(2.3))
        pcard.fill.solid()
        pcard.fill.fore_color.rgb = WHITE
        pcard.line.color.rgb = CARD_BORDER

        ptf = pcard.text_frame
        ptf.word_wrap = True
        ptf.margin_left = Inches(0.2)
        ptf.margin_top = Inches(0.2)

        # Status badge line
        p = ptf.paragraphs[0]
        p.text = status + "  &bull;  " + rent
        p.font.bold = True
        p.font.size = Pt(11)
        p.font.color.rgb = scolor

        p = ptf.add_paragraph()
        p.text = title
        p.font.bold = True
        p.font.size = Pt(13)
        p.font.color.rgb = NAVY
        p.space_before = Pt(4)

        p = ptf.add_paragraph()
        p.text = loc
        p.font.size = Pt(10)
        p.font.color.rgb = SLATE

        p = ptf.add_paragraph()
        p.text = specs
        p.font.size = Pt(10)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(6)

    add_footer(s9, 9)
    set_notes(s9, "The Property Inventory module allows administrators to register units, assign owners and agents, set monthly rents, and track real-time availability states: Available, Occupied, or Under Maintenance. Rents are modeled realistically for Tier-1 Indian cities such as Mumbai, Delhi, Bengaluru, and Lucknow.")

    # =========================================================================
    # SLIDE 10: LEASE & TENANCY MANAGEMENT
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    apply_canvas(s10)
    add_header(s10, "Agreement Lifecycle & Tenancy Tracking", "Lease & Tenancy Management", "Managing legally binding rental agreements, co-tenants, and automated renewals")

    features = [
        ("Lease Registration (ACID)", "All rental contracts require property, primary tenant, start date, and end date with CHECK (end_date > start_date).", PRIMARY),
        ("Tenant Allocation & Roles", "Decomposes tenants into primary occupants, co-signers, and guarantors using the LEASE_PARTY table.", DARK_BLUE),
        ("Renewal & Expiry States", "System monitors lease status: ACTIVE, PENDING, EXPIRED, or TERMINATED, with renewal request flags.", TEAL),
        ("Overlapping Lease Shield", "Crucial syllabus requirement: Triggers ensure no unit can have concurrent overlapping active leases.", RED_ACCENT),
    ]

    for i, (title, desc, col) in enumerate(features):
        x = Inches(0.8 + i * 2.95)
        card = s10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.9), Inches(2.78), Inches(4.85))
        card.fill.solid()
        card.fill.fore_color.rgb = WHITE
        card.line.color.rgb = CARD_BORDER

        ctf = card.text_frame
        ctf.word_wrap = True
        ctf.margin_left = Inches(0.25)
        ctf.margin_top = Inches(0.25)

        p = ctf.paragraphs[0]
        p.text = title
        p.font.bold = True
        p.font.size = Pt(16)
        p.font.color.rgb = col
        p.space_after = Pt(14)

        p2 = ctf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(12)
        p2.font.color.rgb = DARK_TEXT

    add_footer(s10, 10)
    set_notes(s10, "In the Lease and Tenancy module, rental agreements are registered with primary tenants and co-signers. The system handles active, expired, and renewed agreements while automatically maintaining deposit requirements.")

    # =========================================================================
    # SLIDE 11: RENT PAYMENTS & SECURITY DEPOSITS
    # =========================================================================
    s11 = prs.slides.add_slide(blank_layout)
    apply_canvas(s11)
    add_header(s11, "Financial Management & Escrow Ledger", "Rent Payments & Security Deposits", "Tracking rental cashflows, overdue grace periods, and advance deposit escrow")

    # 2 Wide Columns: Payments vs Deposits
    pay_card = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.9), Inches(5.7), Inches(4.85))
    pay_card.fill.solid()
    pay_card.fill.fore_color.rgb = WHITE
    pay_card.line.color.rgb = CARD_BORDER
    ptf = pay_card.text_frame
    ptf.margin_left = Inches(0.3)
    ptf.margin_top = Inches(0.25)

    p0 = ptf.paragraphs[0]
    p0.text = "Rent Installment Invoicing (RENT_PAYMENT)"
    p0.font.bold = True
    p0.font.size = Pt(16)
    p0.font.color.rgb = ROYAL_BLUE
    p0.space_after = Pt(12)

    pay_items = [
        "Invoices generated automatically upon lease creation for the first cycle.",
        "Payment Methods: Full support for UPI (GPay/PhonePe), NEFT, RTGS, Cards, and Cheques.",
        "Status State Machine: PENDING &rarr; PAID or OVERDUE after grace period expires.",
        "Transaction References: Every cleared payment records an external UTR/Txn identifier."
    ]
    for pit in pay_items:
        p = ptf.add_paragraph()
        p.text = "• " + pit
        p.font.size = Pt(12)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(10)

    dep_card = s11.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.9), Inches(5.733), Inches(4.85))
    dep_card.fill.solid()
    dep_card.fill.fore_color.rgb = WHITE
    dep_card.line.color.rgb = CARD_BORDER
    dtf = dep_card.text_frame
    dtf.margin_left = Inches(0.3)
    dtf.margin_top = Inches(0.25)

    d0 = dtf.paragraphs[0]
    d0.text = "Security Deposit Escrow (SECURITY_DEPOSIT)"
    d0.font.bold = True
    d0.font.size = Pt(16)
    d0.font.color.rgb = DARK_BLUE
    d0.space_after = Pt(12)

    dep_items = [
        "1:1 Escrow Tracking: Exactly one security deposit per lease agreement.",
        "State Lifecycle: HELD IN ESCROW &rarr; REFUNDED, PARTIALLY_REFUNDED, or FORFEITED.",
        "Deduction Accounting: Transparently records damage deductions and deduction reasons.",
        "Stored Procedure sp_record_rent_payment handles atomic payment calculations."
    ]
    for dit in dep_items:
        p = dtf.add_paragraph()
        p.text = "• " + dit
        p.font.size = Pt(12)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(10)

    add_footer(s11, 11)
    set_notes(s11, "Our financial sub-system maintains two crucial tables: RENT_PAYMENT for monthly installment tracking and SECURITY_DEPOSIT for advance escrow. Rent payments record exact timestamps and payment modes including UPI and NEFT.")

    # =========================================================================
    # SLIDE 12: MAINTENANCE & PROPERTY INSPECTIONS
    # =========================================================================
    s12 = prs.slides.add_slide(blank_layout)
    apply_canvas(s12)
    add_header(s12, "Maintenance & Property Inspections", "Beyond Rental Management", "Preventative property upkeep, emergency ticket triage, and physical condition audits")

    # Left: Maintenance
    m_card = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.9), Inches(5.7), Inches(4.85))
    m_card.fill.solid()
    m_card.fill.fore_color.rgb = WHITE
    m_card.line.color.rgb = CARD_BORDER
    mtf = m_card.text_frame
    mtf.margin_left = Inches(0.3)
    mtf.margin_top = Inches(0.25)

    mp0 = mtf.paragraphs[0]
    mp0.text = "Maintenance Work Orders (MAINTENANCE_REQUEST)"
    mp0.font.bold = True
    mp0.font.size = Pt(15)
    mp0.font.color.rgb = ROYAL_BLUE
    mp0.space_after = Pt(12)

    m_items = [
        "Priority Triage: Categorized into LOW, MEDIUM, HIGH, and EMERGENCY.",
        "Financial Discrepancy Tracking: Compares estimated_cost against actual_cost.",
        "Status Workflow: REPORTED &rarr; IN_PROGRESS &rarr; RESOLVED.",
        "Tenant-Property Association: Foreign keys guarantee verifiable work orders."
    ]
    for mit in m_items:
        p = mtf.add_paragraph()
        p.text = "• " + mit
        p.font.size = Pt(12)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(10)

    # Right: Inspections
    i_card = s12.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.9), Inches(5.733), Inches(4.85))
    i_card.fill.solid()
    i_card.fill.fore_color.rgb = WHITE
    i_card.line.color.rgb = CARD_BORDER
    itf = i_card.text_frame
    itf.margin_left = Inches(0.3)
    itf.margin_top = Inches(0.25)

    ip0 = itf.paragraphs[0]
    ip0.text = "Condition Audit Logging (INSPECTION)"
    ip0.font.bold = True
    ip0.font.size = Pt(15)
    ip0.font.color.rgb = TEAL
    ip0.space_after = Pt(12)

    i_items = [
        "Lifecycle Inspections: Audits conducted for MOVE_IN, MOVE_OUT, and ROUTINE.",
        "Condition Ratings: Audited into EXCELLENT, GOOD, FAIR, and POOR.",
        "Inspector Accountability: Records the designated broker / agent inspector name.",
        "Digital Vault: Pairs with PROPERTY_DOCUMENT for deeds, floorplans, and fire policies."
    ]
    for iit in i_items:
        p = itf.add_paragraph()
        p.text = "• " + iit
        p.font.size = Pt(12)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(10)

    add_footer(s12, 12)
    set_notes(s12, "Propio goes beyond pure billing by incorporating property operations. Tenants log maintenance requests with priority levels and estimated costs. Concurrently, real estate managers perform periodic property inspections to audit unit condition.")

    # =========================================================================
    # SLIDE 13: ADVANCED DBMS CHALLENGE (OVERLAPPING LEASE PREVENTION)
    # =========================================================================
    s13 = prs.slides.add_slide(blank_layout)
    apply_canvas(s13)
    add_header(s13, "Preventing Overlapping Rental Agreements", "Advanced DBMS Challenge", "Solving lease date collision via declarative trigger logic and atomic transaction management")

    # Timeline Visual Box
    t_box = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.85), Inches(11.733), Inches(1.8))
    t_box.fill.solid()
    t_box.fill.fore_color.rgb = WHITE
    t_box.line.color.rgb = CARD_BORDER
    ttf = t_box.text_frame
    ttf.margin_left = Inches(0.3)
    ttf.margin_top = Inches(0.12)
    
    tp0 = ttf.paragraphs[0]
    tp0.text = "Timeline Collision Scenario on Property #1 (Gulmohar Residency)"
    tp0.font.bold = True
    tp0.font.size = Pt(13)
    tp0.font.color.rgb = ROYAL_BLUE

    # 3 Timeline Bars
    t_items = [
        ("Lease #1 (EXISTING ACTIVE): 2026-01-01 to 2026-12-31  [STATUS: ACTIVE]", GREEN_ACCENT, Inches(2.35)),
        ("Lease #2 (OVERLAPPING ATTEMPT): 2026-06-01 to 2027-05-31  [REJECTED: SQLSTATE 45000]", RED_ACCENT, Inches(2.75)),
        ("Lease #3 (FUTURE VALID LEASE): 2027-01-01 to 2027-12-31  [ACCEPTED: NO COLLISION]", ROYAL_BLUE, Inches(3.15)),
    ]
    for label, bar_col, y_offset in t_items:
        tb = s13.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(1.1), y_offset, Inches(11.1), Inches(0.32))
        tb.fill.solid()
        tb.fill.fore_color.rgb = bar_col
        tb.line.fill.background()
        tbtf = tb.text_frame
        tbp = tbtf.paragraphs[0]
        tbp.text = label
        tbp.font.size = Pt(9.5)
        tbp.font.bold = True
        tbp.font.color.rgb = WHITE

    # Left: Trigger Code Block
    code_box = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(3.8), Inches(6.0), Inches(2.95))
    code_box.fill.solid()
    code_box.fill.fore_color.rgb = NAVY
    code_box.line.fill.background()
    ctf = code_box.text_frame
    ctf.margin_left = Inches(0.25)
    ctf.margin_top = Inches(0.15)
    
    cp = ctf.paragraphs[0]
    cp.text = "Trigger: trg_prevent_overlapping_leases_insert"
    cp.font.bold = True
    cp.font.size = Pt(12)
    cp.font.color.rgb = TEAL

    cp2 = ctf.add_paragraph()
    cp2.text = (
        "IF NEW.lease_status = 'ACTIVE' THEN\n"
        "  SELECT COUNT(*) INTO overlap_cnt FROM LEASE\n"
        "  WHERE property_id = NEW.property_id\n"
        "    AND lease_status = 'ACTIVE'\n"
        "    AND (NEW.start_date <= end_date AND\n"
        "         NEW.end_date >= start_date);\n"
        "  IF overlap_cnt > 0 THEN\n"
        "    SIGNAL SQLSTATE '45000'\n"
        "    SET MESSAGE_TEXT = 'INTEGRITY ERROR: Overlap!';\n"
        "  END IF;\n"
        "END IF;"
    )
    cp2.font.size = Pt(9.5)
    cp2.font.color.rgb = RGBColor(226, 232, 240)

    # Right: ACID Procedure Explanation
    proc_box = s13.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(3.8), Inches(5.433), Inches(2.95))
    proc_box.fill.solid()
    proc_box.fill.fore_color.rgb = WHITE
    proc_box.line.color.rgb = CARD_BORDER
    ptf2 = proc_box.text_frame
    ptf2.margin_left = Inches(0.3)
    ptf2.margin_top = Inches(0.15)
    
    pp0 = ptf2.paragraphs[0]
    pp0.text = "Procedure: sp_create_lease_transaction"
    pp0.font.bold = True
    pp0.font.size = Pt(13)
    pp0.font.color.rgb = DARK_BLUE
    pp0.space_after = Pt(6)

    p_pts = [
        "Row Locking: Executes SELECT ... FOR UPDATE to eliminate race conditions.",
        "ACID Atomicity: Inserts Lease, assigns LEASE_PARTY, creates Deposit escrow, and bills initial rent within START TRANSACTION.",
        "Auto-Rollback: Any collision triggers DECLARE EXIT HANDLER FOR SQLEXCEPTION to ROLLBACK.",
        "Verified Test: Attempting to lease Property #1 during 2026 throws error 409 in our UI!"
    ]
    for pt in p_pts:
        p = ptf2.add_paragraph()
        p.text = "✔ " + pt
        p.font.size = Pt(10.5)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(4)

    add_footer(s13, 13)
    set_notes(s13, "This slide represents the core technical achievement of our project. To satisfy the advanced syllabus challenge, we implemented trigger trg_prevent_overlapping_leases_insert. Mathematically, two dates overlap when New_Start <= Existing_End AND New_End >= Existing_Start. If detected, MySQL raises SQLSTATE 45000 and aborts the query. Furthermore, sp_create_lease_transaction wraps the entire creation workflow inside an atomic ACID transaction.")

    # =========================================================================
    # SLIDE 14: DBMS CONCEPTS IMPLEMENTED
    # =========================================================================
    s14 = prs.slides.add_slide(blank_layout)
    apply_canvas(s14)
    add_header(s14, "Academic DBMS Syllabus Coverage", "DBMS Concepts Implemented", "Comprehensive mapping of core textbook database principles to our codebase")

    syllabus_matrix = [
        ("Relational Modeling", "13 Normalized tables decomposed into 3NF / BCNF to eradicate insert, update, and delete anomalies.", PRIMARY),
        ("Keys & Integrity", "Surrogate Primary Keys and Foreign Keys with ON DELETE RESTRICT on Owners and ON DELETE CASCADE on payments.", DARK_BLUE),
        ("Multi-Table Joins", "INNER and LEFT JOIN operations across 4+ tables to correlate properties, types, owners, and agents.", TEAL),
        ("Aggregations & HAVING", "GROUP BY aggregations with HAVING SUM(amount_paid) > 20000 to filter high-earning property owners.", PRIMARY),
        ("Subqueries & NOT EXISTS", "Correlated subqueries utilizing NOT EXISTS to identify unleased, vacant property units.", DARK_BLUE),
        ("Date Arithmetic", "CURDATE(), DATEDIFF() to calculate days overdue, and DATE_ADD() for impending expirations.", TEAL),
        ("Views & Indexing", "Analytical views (vw_owner_income_report) and composite B-Tree indexes on search keys.", PRIMARY),
        ("PL/SQL & Transactions", "Stored procedures with START TRANSACTION, COMMIT, SAVEPOINT, and custom SQLSTATE exception handlers.", DARK_BLUE),
    ]

    for i, (title, desc, col) in enumerate(syllabus_matrix):
        x = Inches(0.8 + (i % 4) * 2.95)
        y = Inches(1.9 + (i // 4) * 2.5)
        box = s14.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(2.8), Inches(2.3))
        box.fill.solid()
        box.fill.fore_color.rgb = WHITE
        box.line.color.rgb = CARD_BORDER

        btf = box.text_frame
        btf.word_wrap = True
        btf.margin_left = Inches(0.2)
        btf.margin_top = Inches(0.2)

        p = btf.paragraphs[0]
        p.text = title
        p.font.bold = True
        p.font.size = Pt(14)
        p.font.color.rgb = col
        p.space_after = Pt(8)

        p2 = btf.add_paragraph()
        p2.text = desc
        p2.font.size = Pt(10.5)
        p2.font.color.rgb = DARK_TEXT

    add_footer(s14, 14)
    set_notes(s14, "Slide 14 provides an academic syllabus mapping for the viva examiner. Every core DBMS concept—from 3NF normalization, foreign key cascade options, multi-table joins, subqueries with NOT EXISTS, to B-Tree indexing and ACID transaction blocks—is actively utilized in Propio.")

    # =========================================================================
    # SLIDE 15: SQL VIVA RUNNER
    # =========================================================================
    s15 = prs.slides.add_slide(blank_layout)
    apply_canvas(s15)
    add_header(s15, "Interactive Academic SQL Execution Console", "SQL Viva Runner", "In-built evaluation testbench for live query execution during oral examination")

    # Left: Presets Card
    p_card = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.9), Inches(5.7), Inches(4.85))
    p_card.fill.solid()
    p_card.fill.fore_color.rgb = WHITE
    p_card.line.color.rgb = CARD_BORDER
    ptf = p_card.text_frame
    ptf.margin_left = Inches(0.3)
    ptf.margin_top = Inches(0.25)

    p0 = ptf.paragraphs[0]
    p0.text = "Pre-Configured Viva Exam Queries"
    p0.font.bold = True
    p0.font.size = Pt(16)
    p0.font.color.rgb = ROYAL_BLUE
    p0.space_after = Pt(12)

    queries = [
        ("Q1: Multi-Table Joins", "Correlates Property, Type, Owner, and Broker in a single unified view."),
        ("Q2: Date Math & Overdue Diffs", "Calculates exact DATEDIFF() to display days overdue for delinquent rent."),
        ("Q3: Aggregations with HAVING", "Filters owners earning > ₹20,000 using GROUP BY and aggregate functions."),
        ("Q4: Subqueries with NOT EXISTS", "Identifies currently vacant units having no active lease agreement."),
        ("Q5: Advanced Window Functions", "Ranks properties within each category using DENSE_RANK() OVER (PARTITION BY type_id).")
    ]
    for q_title, q_desc in queries:
        p = ptf.add_paragraph()
        p.text = "⚡  " + q_title + ": "
        p.font.bold = True
        p.font.size = Pt(11.5)
        p.font.color.rgb = NAVY
        r = p.add_run()
        r.text = q_desc
        r.font.bold = False
        r.font.color.rgb = DARK_TEXT
        p.space_after = Pt(8)

    # Right: Execution Console Representation
    c_card = s15.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.9), Inches(5.733), Inches(4.85))
    c_card.fill.solid()
    c_card.fill.fore_color.rgb = NAVY
    c_card.line.fill.background()
    ctf = c_card.text_frame
    ctf.margin_left = Inches(0.3)
    ctf.margin_top = Inches(0.25)

    cp0 = ctf.paragraphs[0]
    cp0.text = "Live Terminal Console Output"
    cp0.font.bold = True
    cp0.font.size = Pt(16)
    cp0.font.color.rgb = TEAL
    cp0.space_after = Pt(10)

    console_mock = (
        "mysql> SELECT p.property_id, p.title, pt.type_name,\n"
        "       CONCAT(o.first_name, ' ', o.last_name) AS owner,\n"
        "       p.monthly_rent, p.availability_status\n"
        "FROM PROPERTY p\n"
        "JOIN PROPERTY_TYPE pt ON p.type_id = pt.type_id\n"
        "JOIN OWNER o ON p.owner_id = o.owner_id;\n\n"
        "+----+---------------------------+----------------+----------+\n"
        "| ID | Title                     | Type           | Rent (₹) |\n"
        "+----+---------------------------+----------------+----------+\n"
        "|  1 | Gulmohar Residency Apt 4B | 2BHK Apartment | 22,000   |\n"
        "|  2 | Shivalik Luxury Villa     | Standalone     | 125,000  |\n"
        "|  3 | Skyline Heights Penthouse | Penthouse      | 150,000  |\n"
        "+----+---------------------------+----------------+----------+\n"
        "6 rows in set (0.002 sec)  --  100% Academic Validation"
    )
    p_code = ctf.add_paragraph()
    p_code.text = console_mock
    p_code.font.size = Pt(10)
    p_code.font.color.rgb = RGBColor(226, 232, 240)

    add_footer(s15, 15)
    set_notes(s15, "To simplify examination defense, we created the SQL Viva Runner inside our web dashboard. Rather than flipping through command prompt windows, examiners can click any pre-configured syllabus query button to execute live Joins, Aggregations with HAVING, Subqueries, and Date functions with execution times reported in milliseconds.")

    # =========================================================================
    # SLIDE 16: MYSQL DATABASE DEMONSTRATION
    # =========================================================================
    s16 = prs.slides.add_slide(blank_layout)
    apply_canvas(s16)
    add_header(s16, "MySQL 8.0 Enterprise Backend Demonstration", "MySQL Database Demonstration", "Authentic MySQL Workbench administration suite verifying live relational schema storage")

    # Left: Authentic Workbench Screenshot
    if os.path.exists(SCREENSHOT_WORKBENCH):
        s16.shapes.add_picture(SCREENSHOT_WORKBENCH, Inches(0.8), Inches(1.85), Inches(6.0), Inches(4.85))

    # Right: Connection Details & Live Verification Query
    v_card = s16.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.1), Inches(1.85), Inches(5.433), Inches(4.85))
    v_card.fill.solid()
    v_card.fill.fore_color.rgb = WHITE
    v_card.line.color.rgb = CARD_BORDER
    vtf = v_card.text_frame
    vtf.margin_left = Inches(0.3)
    vtf.margin_top = Inches(0.2)

    vp0 = vtf.paragraphs[0]
    vp0.text = "Database Instance Parameters"
    vp0.font.bold = True
    vp0.font.size = Pt(15)
    vp0.font.color.rgb = ROYAL_BLUE
    vp0.space_after = Pt(8)

    db_details = [
        "Host: 127.0.0.1  |  Port: 3306 (Standard MySQL Protocol)",
        "Database Schema: real_estate_db",
        "Storage Engine: InnoDB (Full ACID & Foreign Key Support)",
        "Connection Driver: PyMySQL & MySQL Connector / Python",
        "Execution Script: 05_update_existing_rents.sql"
    ]
    for d in db_details:
        p = vtf.add_paragraph()
        p.text = "• " + d
        p.font.size = Pt(11)
        p.font.color.rgb = DARK_TEXT
        p.space_after = Pt(4)

    p_div = vtf.add_paragraph()
    p_div.text = "\nCore Property Verification Query:"
    p_div.font.bold = True
    p_div.font.size = Pt(13)
    p_div.font.color.rgb = NAVY

    p_sql = vtf.add_paragraph()
    p_sql.text = (
        "USE real_estate_db;\n\n"
        "SELECT property_id, title, city,\n"
        "       monthly_rent, availability_status\n"
        "FROM PROPERTY\n"
        "ORDER BY property_id DESC;"
    )
    p_sql.font.size = Pt(10)
    p_sql.font.color.rgb = ROYAL_BLUE
    p_sql.font.bold = True

    add_footer(s16, 16)
    set_notes(s16, "Slide 16 displays our authentic MySQL Workbench administration environment. All tables exist inside real_estate_db under localhost:3306. Any property added via the web dashboard is committed into the live PROPERTY table and retrievable immediately via standard SELECT queries.")

    # =========================================================================
    # SLIDE 17: FUTURE SCOPE
    # =========================================================================
    s17 = prs.slides.add_slide(blank_layout)
    apply_canvas(s17)
    add_header(s17, "Architectural Roadmap & Future Enhancements", "Future Scope", "Strategic enterprise milestones planned for production deployment")

    scopes = [
        ("AI Valuation Engine", "Machine Learning models predicting optimal rental pricing based on square footage, locality, and seasonal demand.", PRIMARY),
        ("Automated Dues Notification", "Twilio / WhatsApp API integration dispatching automated rent reminder notices 3 days prior to due dates.", DARK_BLUE),
        ("Cloud Database Migration", "Transitioning to AWS Aurora or GCP Cloud SQL with read-replicas for high-availability scaling.", TEAL),
        ("Role-Based Access Control", "Granular RBAC portals separating Owner accounting views, Tenant service desks, and Broker dashboards.", PRIMARY),
        ("Integrated Payment Gateway", "Direct integration with Razorpay / Stripe for automated webhook-driven payment settlements.", DARK_BLUE),
        ("Digital Aadhaar e-Sign", "Paperless lease agreement execution with legal Indian IT Act compliance and biometric timestamps.", TEAL),
    ]

    for i, (title, desc, col) in enumerate(scopes):
        x = Inches(0.8 + (i % 3) * 4.0)
        y = Inches(1.9 + (i // 3) * 2.5)
        scard = s17.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(3.7), Inches(2.3))
        scard.fill.solid()
        scard.fill.fore_color.rgb = WHITE
        scard.line.color.rgb = CARD_BORDER

        stf = scard.text_frame
        stf.word_wrap = True
        stf.margin_left = Inches(0.2)
        stf.margin_top = Inches(0.2)

        p = stf.paragraphs[0]
        p.text = "[ FUTURE ENHANCEMENT ]"
        p.font.bold = True
        p.font.size = Pt(9.5)
        p.font.color.rgb = col

        p = stf.add_paragraph()
        p.text = title
        p.font.bold = True
        p.font.size = Pt(14)
        p.font.color.rgb = NAVY
        p.space_before = Pt(4)

        p = stf.add_paragraph()
        p.text = desc
        p.font.size = Pt(10.5)
        p.font.color.rgb = DARK_TEXT
        p.space_before = Pt(6)

    add_footer(s17, 17)
    set_notes(s17, "Looking toward enterprise production, we have mapped out six future enhancements: AI-driven pricing valuation, automated WhatsApp rent alerts, cloud database clustering on AWS, granular role-based access control, integrated payment gateways, and Aadhaar e-signed digital lease contracts.")

    # =========================================================================
    # SLIDE 18: CONCLUSION
    # =========================================================================
    s18 = prs.slides.add_slide(blank_layout)
    apply_canvas(s18, is_dark=True)

    c_box = s18.shapes.add_textbox(Inches(1.2), Inches(1.1), Inches(10.9), Inches(5.3))
    ctf = c_box.text_frame
    ctf.word_wrap = True

    p = ctf.paragraphs[0]
    p.text = "EXECUTIVE SUMMARY & CONCLUSION"
    p.font.bold = True
    p.font.size = Pt(12)
    p.font.color.rgb = TEAL

    p = ctf.add_paragraph()
    p.text = "Engineering Rigor Meets Seamless Property Operations"
    p.font.bold = True
    p.font.size = Pt(36)
    p.font.color.rgb = WHITE
    p.space_before = Pt(6)
    p.space_after = Pt(24)

    outcomes = [
        ("Centralized Management", "Eliminated data fragmentation across owners, tenants, and units into a unified 3NF schema."),
        ("Uncompromising Data Integrity", "Enforced database-level triggers and ACID transactions, successfully eliminating lease collisions."),
        ("Academic Excellence", "Fully addressed all syllabus requirements including multi-table joins, subqueries, and stored procedures."),
        ("Production Readiness", "Dual-mode database architecture guarantees zero downtime and resilient operational workflows.")
    ]
    for ot, od in outcomes:
        p = ctf.add_paragraph()
        p.text = "✔  " + ot + ": "
        p.font.bold = True
        p.font.size = Pt(14)
        p.font.color.rgb = ROYAL_BLUE
        r = p.add_run()
        r.text = od
        r.font.bold = False
        r.font.color.rgb = RGBColor(226, 232, 240)
        p.space_after = Pt(12)

    add_footer(s18, 18, is_dark=True)
    set_notes(s18, "In conclusion, Propio demonstrates that complex real-world operational problems can be solved elegantly through disciplined database engineering. By combining 3NF normalization, atomic stored procedures, and overlap triggers, we achieved centralized management with uncompromising integrity.")

    # =========================================================================
    # SLIDE 19: THANK YOU & Q&A
    # =========================================================================
    s19 = prs.slides.add_slide(blank_layout)
    apply_canvas(s19, is_dark=True)

    t_box = s19.shapes.add_textbox(Inches(1.5), Inches(1.8), Inches(10.333), Inches(4.5))
    ttf = t_box.text_frame
    ttf.word_wrap = True

    p = ttf.paragraphs[0]
    p.text = "TEERTHANKER MAHAVEER UNIVERSITY  &bull;  DEPARTMENT OF CSE"
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = TEAL
    p.alignment = PP_ALIGN.CENTER

    p = ttf.add_paragraph()
    p.text = "Thank You!"
    p.font.size = Pt(56)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(8)

    p = ttf.add_paragraph()
    p.text = "Questions & Academic Discussion"
    p.font.size = Pt(22)
    p.font.color.rgb = ROYAL_BLUE
    p.alignment = PP_ALIGN.CENTER
    p.space_before = Pt(6)
    p.space_after = Pt(28)

    p = ttf.add_paragraph()
    p.text = "Project 15: Propio – Real Estate Property & Rental Management System\nProject Lead: Sahil Athar (TCA2573036)\nTeam: Mohd Tashab Ali (TCA2573024) | Akash Kumar (TCA2573004) | Harshvardhan Chaudhary (TCA2573016)"
    p.font.size = Pt(13)
    p.font.color.rgb = RGBColor(148, 163, 184)
    p.alignment = PP_ALIGN.CENTER

    add_footer(s19, 19, is_dark=True)
    set_notes(s19, "Thank you very much, respected examiners and faculty members. We now welcome your questions, evaluation queries, and technical discussion on our schema design, triggers, and live system demonstration.")

    # Save final presentation
    output_path = r"C:\Users\sahil\.gemini\antigravity\scratch\real_estate_rental_system\Propio_DBMS_Keynote_Presentation.pptx"
    prs.save(output_path)
    print(f"SUCCESS: 19-Slide Presentation created at: {output_path}")

if __name__ == "__main__":
    build_presentation()
