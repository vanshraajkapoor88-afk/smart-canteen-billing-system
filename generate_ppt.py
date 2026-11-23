import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6] # Blank layout

    # Color Palette (Modern Tech Theme)
    BG_DARK = RGBColor(15, 23, 42)        # Slate 900 #0F172A
    CARD_BG = RGBColor(30, 41, 59)        # Slate 800 #1E293B
    CARD_BORDER = RGBColor(51, 65, 85)    # Slate 700 #334155
    ACCENT_CYAN = RGBColor(56, 189, 248)  # Sky 400 #38BDF8
    ACCENT_GREEN = RGBColor(52, 211, 153) # Emerald 400 #34D399
    ACCENT_YELLOW = RGBColor(251, 191, 36)# Amber 400 #FBBF24
    TEXT_LIGHT = RGBColor(248, 250, 252)  # Slate 50
    TEXT_MUTED = RGBColor(148, 163, 184)  # Slate 400

    def add_bg(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_DARK
        bg.line.fill.background()
        return bg

    def add_header(slide, category, title):
        # Category pill/subtitle
        cat_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.7), Inches(0.4))
        tf_cat = cat_box.text_frame
        tf_cat.word_wrap = True
        p_cat = tf_cat.paragraphs[0]
        p_cat.text = category.upper()
        p_cat.font.size = Pt(11)
        p_cat.font.bold = True
        p_cat.font.color.rgb = ACCENT_CYAN
        p_cat.font.name = "Segoe UI"

        # Main slide title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.7), Inches(0.8))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title
        p_title.font.size = Pt(24)
        p_title.font.bold = True
        p_title.font.color.rgb = TEXT_LIGHT
        p_title.font.name = "Segoe UI"

    def add_card(slide, left, top, width, height, title, subtitle="", border_color=CARD_BORDER):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
        card.fill.solid()
        card.fill.fore_color.rgb = CARD_BG
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)

        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = Inches(0.25)
        tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.25)
        tf.margin_bottom = Inches(0.25)

        if title:
            p = tf.paragraphs[0]
            p.text = title
            p.font.size = Pt(15)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN
            p.font.name = "Segoe UI"

        if subtitle:
            p2 = tf.add_paragraph()
            p2.text = subtitle
            p2.font.size = Pt(11)
            p2.font.color.rgb = TEXT_MUTED
            p2.font.name = "Segoe UI"
            p2.space_before = Pt(6)

        return card

    # ============================================================
    # SLIDE 1: Title Slide (Featuring Team & Mentor prominently)
    # ============================================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1)

    # Accent decorative bar
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.1), Inches(1.2), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT_CYAN
    bar.line.fill.background()

    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.3), Inches(11.7), Inches(2.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p_badge = tf1.paragraphs[0]
    p_badge.text = "1ST-YEAR B.TECH CSE HACKATHON PROJECT"
    p_badge.font.size = Pt(12)
    p_badge.font.bold = True
    p_badge.font.color.rgb = ACCENT_GREEN
    p_badge.font.name = "Segoe UI"

    p_main = tf1.add_paragraph()
    p_main.text = "Smart Canteen POS & Billing System"
    p_main.font.size = Pt(36)
    p_main.font.bold = True
    p_main.font.color.rgb = TEXT_LIGHT
    p_main.font.name = "Segoe UI"
    p_main.space_before = Pt(4)

    p_sub = tf1.add_paragraph()
    p_sub.text = "A high-performance Point-of-Sale engine engineered in pure C with dynamic memory allocation, binary persistence, and student loyalty rewards."
    p_sub.font.size = Pt(13)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.font.name = "Segoe UI"
    p_sub.space_before = Pt(8)

    # Team & Teacher Introduction Grid on Page 1
    # 3 Student Cards
    students = [
        ("Lead Developer", "Core Architecture", "Team Role"),
        ("Systems Developer", "Data Structures", "Team Role"),
        ("QA & Loyalty Dev", "Loyalty & Testing", "Team Role")
    ]
    card_w = Inches(2.75)
    for i, (name, sap, role) in enumerate(students):
        scard = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i * 2.95), Inches(3.9), card_w, Inches(1.7))
        scard.fill.solid()
        scard.fill.fore_color.rgb = CARD_BG
        scard.line.color.rgb = ACCENT_CYAN
        scard.line.width = Pt(1.2)
        stf = scard.text_frame
        stf.word_wrap = True
        stf.margin_left = Inches(0.2)
        stf.margin_top = Inches(0.2)

        sp1 = stf.paragraphs[0]
        sp1.text = name
        sp1.font.size = Pt(15)
        sp1.font.bold = True
        sp1.font.color.rgb = TEXT_LIGHT
        sp1.font.name = "Segoe UI"

        sp2 = stf.add_paragraph()
        sp2.text = sap
        sp2.font.size = Pt(12)
        sp2.font.bold = True
        sp2.font.color.rgb = ACCENT_CYAN
        sp2.font.name = "Segoe UI"
        sp2.space_before = Pt(4)

        sp3 = stf.add_paragraph()
        sp3.text = "B.Tech CSE"
        sp3.font.size = Pt(10)
        sp3.font.color.rgb = TEXT_MUTED
        sp3.font.name = "Segoe UI"

    # Teacher / Mentor Card
    tcard = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.65), Inches(3.9), Inches(2.85), Inches(1.7))
    tcard.fill.solid()
    tcard.fill.fore_color.rgb = CARD_BG
    tcard.line.color.rgb = ACCENT_GREEN
    tcard.line.width = Pt(1.5)
    ttf = tcard.text_frame
    ttf.word_wrap = True
    ttf.margin_left = Inches(0.2)
    ttf.margin_top = Inches(0.2)

    tp1 = ttf.paragraphs[0]
    tp1.text = "Faculty Mentor"
    tp1.font.size = Pt(15)
    tp1.font.bold = True
    tp1.font.color.rgb = ACCENT_GREEN
    tp1.font.name = "Segoe UI"

    tp2 = ttf.add_paragraph()
    tp2.text = "Teacher In-Charge"
    tp2.font.size = Pt(12)
    tp2.font.bold = True
    tp2.font.color.rgb = TEXT_LIGHT
    tp2.font.name = "Segoe UI"
    tp2.space_before = Pt(4)

    tp3 = ttf.add_paragraph()
    tp3.text = "Hackathon Faculty Mentor"
    tp3.font.size = Pt(10)
    tp3.font.color.rgb = TEXT_MUTED
    tp3.font.name = "Segoe UI"

    # Tech Stack Footer Bar
    meta_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.9), Inches(11.7), Inches(0.9))
    meta_card.fill.solid()
    meta_card.fill.fore_color.rgb = CARD_BG
    meta_card.line.color.rgb = CARD_BORDER
    tf_meta = meta_card.text_frame
    tf_meta.word_wrap = True
    p_m = tf_meta.paragraphs[0]
    p_m.text = "Tech Stack: Standard C99  |  Storage: Binary Files (.dat)  |  Memory: Dynamic Heap (malloc/free)"
    p_m.font.size = Pt(11)
    p_m.font.bold = True
    p_m.font.color.rgb = ACCENT_CYAN
    p_m.font.name = "Segoe UI"
    p_m.alignment = PP_ALIGN.CENTER

    # ============================================================
    # SLIDE 2: Dedicated Team & Mentor Profile Slide
    # ============================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2)
    add_header(s2, "Team & Mentorship", "Project Contributors & Faculty In-Charge")

    # 4 Detailed Profile Cards
    profiles = [
        ("Lead Developer", "Core Architecture", "Team Contributor", "System Architecture & Core Logic", [
            "Engineered modular C structure",
            "Implemented binary file I/O (.dat)",
            "Integrated cross-platform color console"
        ], ACCENT_CYAN),
        ("Systems Developer", "Data Structures", "Team Contributor", "Data Structures & Dynamic Cart", [
            "Designed dynamic memory cart (malloc/free)",
            "Built item add/removal algorithms",
            "Implemented stock validation logic"
        ], ACCENT_CYAN),
        ("QA & Loyalty Dev", "Loyalty & Testing", "Team Contributor", "Loyalty Engine & Testing", [
            "Built student loyalty cashback engine",
            "Designed automated combo-offer logic",
            "Handled input edge-case sanitization"
        ], ACCENT_CYAN),
        ("Faculty Mentor", "Project Guide", "Academic Advisor", "Hackathon Mentorship & Review", [
            "Project scope definition & guidance",
            "Validation of algorithm efficiency",
            "Hackathon evaluation oversight"
        ], ACCENT_GREEN)
    ]

    p_w = Inches(2.75)
    for i, (p_name, p_id, p_role, p_sub, points, col) in enumerate(profiles):
        pcard = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8 + i * 2.95), Inches(1.8), p_w, Inches(4.9))
        pcard.fill.solid()
        pcard.fill.fore_color.rgb = CARD_BG
        pcard.line.color.rgb = col
        pcard.line.width = Pt(1.5)
        ptf = pcard.text_frame
        ptf.word_wrap = True
        ptf.margin_left = Inches(0.2)
        ptf.margin_top = Inches(0.2)

        p1 = ptf.paragraphs[0]
        p1.text = p_name
        p1.font.size = Pt(15)
        p1.font.bold = True
        p1.font.color.rgb = TEXT_LIGHT
        p1.font.name = "Segoe UI"

        p2 = ptf.add_paragraph()
        p2.text = p_id
        p2.font.size = Pt(11)
        p2.font.bold = True
        p2.font.color.rgb = col
        p2.font.name = "Segoe UI"
        p2.space_before = Pt(3)

        p3 = ptf.add_paragraph()
        p3.text = p_role
        p3.font.size = Pt(10)
        p3.font.color.rgb = TEXT_MUTED
        p3.font.name = "Segoe UI"
        p3.space_before = Pt(2)

        div = ptf.add_paragraph()
        div.text = "─────────────────────"
        div.font.size = Pt(8)
        div.font.color.rgb = CARD_BORDER
        div.space_before = Pt(6)

        for pt in points:
            pp = ptf.add_paragraph()
            pp.text = "• " + pt
            pp.font.size = Pt(10)
            pp.font.color.rgb = TEXT_MUTED
            pp.font.name = "Segoe UI"
            pp.space_before = Pt(6)

    # ============================================================
    # SLIDE 3: Problem Statement
    # ============================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3)
    add_header(s3, "The Challenge", "Real-World Campus Canteen Bottlenecks")

    card_w = Inches(3.7)
    card_h = Inches(4.8)
    top_pos = Inches(1.8)

    c1 = add_card(s3, Inches(0.8), top_pos, card_w, card_h, "1. Peak-Hour Rush", border_color=RGBColor(239, 68, 68))
    tf_c1 = c1.text_frame
    for it in [
        "Massive queues during 15-minute lecture breaks.",
        "Manual chit-writing wastes 45-60 seconds per order.",
        "Cashier errors in tallying prices and taxes under rush."
    ]:
        p = tf_c1.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    c2 = add_card(s3, Inches(4.8), top_pos, card_w, card_h, "2. Inventory Blindness", border_color=ACCENT_YELLOW)
    tf_c2 = c2.text_frame
    for it in [
        "Students stand in line only to discover items are sold out.",
        "No real-time stock shields to prevent overselling.",
        "Kitchen staff lacks low-stock threshold warnings."
    ]:
        p = tf_c2.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    c3 = add_card(s3, Inches(8.8), top_pos, card_w, card_h, "3. Accounting & Loyalty Gaps", border_color=ACCENT_CYAN)
    tf_c3 = c3.text_frame
    for it in [
        "Paper receipts get lost, making daily auditing impossible.",
        "Zero incentives or loyalty perks for repeat student customers.",
        "Heavy cloud POS apps require expensive internet and database servers."
    ]:
        p = tf_c3.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ============================================================
    # SLIDE 4: The Proposed Solution
    # ============================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4)
    add_header(s4, "Our Solution", "Lightweight, Crash-Proof POS Engine in C")

    grid_w = Inches(5.6)
    grid_h = Inches(2.2)

    s4_cards = [
        (Inches(0.8), Inches(1.8), "Self-Service Ordering Terminal", "Intuitive terminal flow numbered 1 to n. Customers browse menus, add/remove items dynamically, and checkout in under 10 seconds.", ACCENT_CYAN),
        (Inches(6.9), Inches(1.8), "Automated Stock Shielding", "Inventory levels decrement in real-time. Items below 5 units display yellow warnings; zero-stock items display [SOLD OUT] and block orders.", ACCENT_YELLOW),
        (Inches(0.8), Inches(4.4), "Roll-Number Loyalty Engine", "Students enter their college roll number to earn 5% cashback on every order, redeemable as immediate cash discounts on their next meal.", ACCENT_GREEN),
        (Inches(6.9), Inches(4.4), "Zero-Dependency Architecture", "No web framework, no SQL databases, no heavy node modules. Native compiled C binary runs smoothly on any basic computer.", ACCENT_CYAN)
    ]
    for left, top, title, desc, col in s4_cards:
        add_card(s4, left, top, grid_w, grid_h, title, desc, border_color=col)

    # ============================================================
    # SLIDE 5: System Architecture & Modular Design
    # ============================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5)
    add_header(s5, "System Architecture", "Modular C Engineering (.h & .c Separation)")

    mod_w = Inches(3.7)
    mod_h = Inches(4.8)

    m1 = add_card(s5, Inches(0.8), Inches(1.8), mod_w, mod_h, "Header Contracts (include/)", border_color=ACCENT_CYAN)
    tf_m1 = m1.text_frame
    for p_txt in [
        "models.h: Core structs (Item, CartItem, Cart, Student, Order)",
        "colors.h: Cross-platform ANSI color sequences & Windows console mode",
        "file_manager.h: File I/O function prototypes",
        "customer.h & admin.h: Business logic API contracts"
    ]:
        p = tf_m1.add_paragraph()
        p.text = "• " + p_txt
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    m2 = add_card(s5, Inches(4.8), Inches(1.8), mod_w, mod_h, "Logic Engines (src/)", border_color=ACCENT_GREEN)
    tf_m2 = m2.text_frame
    for p_txt in [
        "main.c: Clean 3-option startup loop and process control",
        "customer.c: Dynamic cart allocation & loyalty cashback engine",
        "admin.c: Password-authenticated CRUD & sales reports",
        "ui_utils.c: ASCII formatting, receipt printing, and _getch() handlers"
    ]:
        p = tf_m2.add_paragraph()
        p.text = "• " + p_txt
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    m3 = add_card(s5, Inches(8.8), Inches(1.8), mod_w, mod_h, "Persistence Layer (data/)", border_color=ACCENT_YELLOW)
    tf_m3 = m3.text_frame
    for p_txt in [
        "data/menu.dat: Binary storage of food catalog & stock",
        "data/sales.dat: Append-only ledger of completed tax invoices",
        "data/students.dat: Direct-access student loyalty balances",
        "Zero SQL Overhead: Direct byte serialization with fread/fwrite"
    ]:
        p = tf_m3.add_paragraph()
        p.text = "• " + p_txt
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ============================================================
    # SLIDE 6: Memory Management Deep-Dive
    # ============================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_bg(s6)
    add_header(s6, "Low-Level CS Fundamentals", "Dynamic Heap Memory vs Fixed-Width Binary Layout")

    card_half_w = Inches(5.6)
    card_half_h = Inches(4.8)

    c_left = add_card(s6, Inches(0.8), Inches(1.8), card_half_w, card_half_h, "Dynamic Cart (malloc / realloc / free)", border_color=ACCENT_GREEN)
    tf_l = c_left.text_frame
    for pt in [
        "Memory allocated on demand using malloc(initial_cap * sizeof(CartItem)).",
        "Geometric Expansion: When cart is full, capacity doubles via realloc():\n  new_cap = current_cap * 2",
        "Items shifted linearly during cart removal to avoid memory fragmentation.",
        "Zero Memory Leaks: Cart heap memory is strictly deallocated with free_cart() on checkout or cancellation."
    ]:
        p = tf_l.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    c_right = add_card(s6, Inches(6.9), Inches(1.8), card_half_w, card_half_h, "Fixed-Width Binary Persistence", border_color=ACCENT_CYAN)
    tf_r = c_right.text_frame
    for pt in [
        "Why no pointers in stored structs? Writing a pointer saves memory addresses that turn into garbage after program termination.",
        "Fixed-size arrays (char name[40]) ensure exact byte-level alignment across disk I/O.",
        "Direct Record Seeking: Uses fseek(fp, id * sizeof(Item), SEEK_SET) for O(1) in-place record updates.",
        "Soft Deletion: is_active flag allows removing items without invalidating historical sales receipts."
    ]:
        p = tf_r.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ============================================================
    # SLIDE 7: Smart Features & Innovation Highlights
    # ============================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_bg(s7)
    add_header(s7, "Hackathon Highlights", "Features That Make This Project Stand Out")

    f_w = Inches(5.6)
    f_h = Inches(2.2)
    features = [
        (Inches(0.8), Inches(1.8), "1. Dual S.No / ID Resolver", "Customers select food items using clean serial numbers 1 to n. The engine automatically maps the serial number to the internal product ID.", ACCENT_CYAN),
        (Inches(6.9), Inches(1.8), "2. Student Loyalty Cashback", "Every rupee spent earns 5% digital cashback in points (1 Point = Rs. 1). Students redeem points at checkout with instant subtotal deductions.", ACCENT_GREEN),
        (Inches(0.8), Inches(4.4), "3. Smart Combo-Offer Engine", "The engine inspects cart categories in real-time. If a student pairs any meal/snack with a beverage, an instant Rs. 10 combo discount applies.", ACCENT_YELLOW),
        (Inches(6.9), Inches(4.4), "4. Daily Sales & Best-Seller Analytics", "Admin reports aggregate gross turnover, GST tax liabilities, and identify the #1 most popular dish sold during peak hours.", ACCENT_CYAN)
    ]
    for left, top, title, desc, col in features:
        add_card(s7, left, top, f_w, f_h, title, desc, border_color=col)

    # ============================================================
    # SLIDE 8: Robustness & Defensive Programming
    # ============================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_bg(s8)
    add_header(s8, "Engineering Excellence", "Defensive Programming & Bug-Proofing")

    r_w = Inches(3.7)
    r_h = Inches(4.8)

    r1 = add_card(s8, Inches(0.8), Inches(1.8), r_w, r_h, "Input Sanitization", border_color=ACCENT_CYAN)
    tf_r1 = r1.text_frame
    for it in [
        "Strict scanf() return value verification.",
        "Automatic stdin buffer clearing with while(getchar() != '\\n') prevents infinite input loops.",
        "Numeric bound validation on item serial numbers and quantities."
    ]:
        p = tf_r1.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    r2 = add_card(s8, Inches(4.8), Inches(1.8), r_w, r_h, "Smooth Terminal UI", border_color=ACCENT_GREEN)
    tf_r2 = r2.text_frame
    for it in [
        "Replaced fragile double-getchar pauses with native Windows _getch().",
        "Screen advances instantly on any single keypress.",
        "Password masking (* characters) protects admin credentials from shoulder surfing."
    ]:
        p = tf_r2.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    r3 = add_card(s8, Inches(8.8), Inches(1.8), r_w, r_h, "File System Safety", border_color=ACCENT_YELLOW)
    tf_r3 = r3.text_frame
    for it in [
        "Self-Healing Data Layer: _mkdir('data') creates directories automatically if missing.",
        "Auto-seeding default menu & students on first launch.",
        "Safe binary appending ensures sales ledgers are never overwritten."
    ]:
        p = tf_r3.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ============================================================
    # SLIDE 9: Live Demonstration & Workflow
    # ============================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_bg(s9)
    add_header(s9, "System Walkthrough", "Live Operational Workflow (Terminal & Billing)")

    flow_w = Inches(2.7)
    flow_h = Inches(4.8)
    steps = [
        (Inches(0.8), "Step 1: Auth / ID", "Enter Roll No (e.g. 2026CSE001) or choose GUEST. System immediately loads your loyalty point balance.", ACCENT_CYAN),
        (Inches(3.8), "Step 2: Add Items", "Browse numbered menu (1 to n). Select item and quantity. Dynamic cart expands; stock decrements.", ACCENT_GREEN),
        (Inches(6.8), "Step 3: Discounts", "System auto-detects combos (Rs. 10 off) and prompts to redeem loyalty cashback points.", ACCENT_YELLOW),
        (Inches(9.8), "Step 4: Invoice", "Select UPI/Cash/Card. Prints GST-compliant receipt and logs transaction to sales.dat.", ACCENT_CYAN)
    ]
    for left, title, desc, col in steps:
        add_card(s9, left, Inches(1.8), flow_w, flow_h, title, desc, border_color=col)

    # ============================================================
    # SLIDE 10: Future Roadmap
    # ============================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_bg(s10)
    add_header(s10, "Future Enhancements", "Scalability & Next Iterations")

    road_w = Inches(5.6)
    road_h = Inches(2.2)
    roadmap = [
        (Inches(0.8), Inches(1.8), "RFID / NFC Student Card Tap", "Integrate USB smart card readers so students can tap their physical college ID cards for instant zero-touch authentication.", ACCENT_CYAN),
        (Inches(6.9), Inches(1.8), "Kitchen Display System (KDS)", "Add a TCP/IP socket server in C to broadcast newly placed orders in real-time to kitchen preparation screens.", ACCENT_GREEN),
        (Inches(0.8), Inches(4.4), "Dynamic QR Code Generation", "Generate UPI payment QR codes directly in the terminal using ASCII blocks or thermal receipt printers.", ACCENT_YELLOW),
        (Inches(6.9), Inches(4.4), "Multi-Counter Concurrency", "Implement multi-threading with mutex locks (pthread) to support multiple POS terminals accessing one central datastore.", ACCENT_CYAN)
    ]
    for left, top, title, desc, col in roadmap:
        add_card(s10, left, top, road_w, road_h, title, desc, border_color=col)

    # ============================================================
    # SLIDE 11: Conclusion & Q&A
    # ============================================================
    s11 = prs.slides.add_slide(blank_layout)
    add_bg(s11)

    b11 = s11.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.4), Inches(1.2), Inches(0.08))
    b11.fill.solid()
    b11.fill.fore_color.rgb = ACCENT_GREEN
    b11.line.fill.background()

    tb11 = s11.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.7), Inches(4.8))
    tf11 = tb11.text_frame
    tf11.word_wrap = True

    p_end_badge = tf11.paragraphs[0]
    p_end_badge.text = "SUMMARY & CONCLUSION"
    p_end_badge.font.size = Pt(12)
    p_end_badge.font.bold = True
    p_end_badge.font.color.rgb = ACCENT_CYAN
    p_end_badge.font.name = "Segoe UI"

    p_end_title = tf11.add_paragraph()
    p_end_title.text = "Thank You!\nQuestions & Live Demonstration"
    p_end_title.font.size = Pt(36)
    p_end_title.font.bold = True
    p_end_title.font.color.rgb = TEXT_LIGHT
    p_end_title.font.name = "Segoe UI"
    p_end_title.space_before = Pt(4)

    p_end_team = tf11.add_paragraph()
    p_end_team.text = "Contributors: Lead Developer  |  Systems Developer  |  QA & Loyalty Dev\nFaculty Advisor: Academic Mentorship"
    p_end_team.font.size = Pt(13)
    p_end_team.font.bold = True
    p_end_team.font.color.rgb = ACCENT_GREEN
    p_end_team.font.name = "Segoe UI"
    p_end_team.space_before = Pt(14)

    p_end_sub = tf11.add_paragraph()
    p_end_sub.text = "GitHub Repository: https://github.com/vanshraajkapoor88-afk/smart-canteen-billing-system\nBuilt with Standard C99  |  Ready for Live Evaluation"
    p_end_sub.font.size = Pt(13)
    p_end_sub.font.color.rgb = TEXT_MUTED
    p_end_sub.font.name = "Segoe UI"
    p_end_sub.space_before = Pt(10)

    output_path = "Smart_Canteen_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to {output_path}")

if __name__ == "__main__":
    create_presentation()
