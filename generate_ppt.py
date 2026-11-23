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
    BG_DARK = RGBColor(15, 23, 42)      # Slate 900 #0F172A
    CARD_BG = RGBColor(30, 41, 59)      # Slate 800 #1E293B
    CARD_BORDER = RGBColor(51, 65, 85)  # Slate 700 #334155
    ACCENT_CYAN = RGBColor(56, 189, 248) # Sky 400 #38BDF8
    ACCENT_GREEN = RGBColor(52, 211, 153) # Emerald 400 #34D399
    ACCENT_YELLOW = RGBColor(251, 191, 36) # Amber 400 #FBBF24
    TEXT_LIGHT = RGBColor(248, 250, 252) # Slate 50
    TEXT_MUTED = RGBColor(148, 163, 184) # Slate 400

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
            p.font.size = Pt(16)
            p.font.bold = True
            p.font.color.rgb = ACCENT_CYAN
            p.font.name = "Segoe UI"

        if subtitle:
            p2 = tf.add_paragraph()
            p2.text = subtitle
            p2.font.size = Pt(12)
            p2.font.color.rgb = TEXT_MUTED
            p2.font.name = "Segoe UI"
            p2.space_before = Pt(6)

        return card

    # ============================================================
    # SLIDE 1: Title Slide
    # ============================================================
    s1 = prs.slides.add_slide(blank_layout)
    add_bg(s1)

    # Accent decorative bar
    bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(1.2), Inches(0.08))
    bar.fill.solid()
    bar.fill.fore_color.rgb = ACCENT_CYAN
    bar.line.fill.background()

    tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(2.1), Inches(11.5), Inches(3.2))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p_badge = tf1.paragraphs[0]
    p_badge.text = "1ST-YEAR B.TECH CSE HACKATHON PROJECT"
    p_badge.font.size = Pt(13)
    p_badge.font.bold = True
    p_badge.font.color.rgb = ACCENT_GREEN
    p_badge.font.name = "Segoe UI"

    p_main = tf1.add_paragraph()
    p_main.text = "Smart Canteen POS &\nBilling System"
    p_main.font.size = Pt(44)
    p_main.font.bold = True
    p_main.font.color.rgb = TEXT_LIGHT
    p_main.font.name = "Segoe UI"
    p_main.space_before = Pt(8)

    p_sub = tf1.add_paragraph()
    p_sub.text = "A high-performance, modular Point-of-Sale engine engineered in pure C with dynamic memory allocation, binary persistence, and student loyalty rewards."
    p_sub.font.size = Pt(15)
    p_sub.font.color.rgb = TEXT_MUTED
    p_sub.font.name = "Segoe UI"
    p_sub.space_before = Pt(16)

    # Metadata card at bottom
    meta_card = s1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(5.8), Inches(11.7), Inches(1.1))
    meta_card.fill.solid()
    meta_card.fill.fore_color.rgb = CARD_BG
    meta_card.line.color.rgb = CARD_BORDER
    tf_meta = meta_card.text_frame
    tf_meta.word_wrap = True
    p_m = tf_meta.paragraphs[0]
    p_m.text = "Tech Stack: Standard C99  |  Architecture: Modular (.h/.c)  |  Storage: Binary File Handling  |  Memory: Dynamic Heap (malloc/realloc/free)"
    p_m.font.size = Pt(12)
    p_m.font.bold = True
    p_m.font.color.rgb = ACCENT_CYAN
    p_m.font.name = "Segoe UI"
    p_m.alignment = PP_ALIGN.CENTER

    # ============================================================
    # SLIDE 2: Problem Statement
    # ============================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_bg(s2)
    add_header(s2, "The Challenge", "Real-World Campus Canteen Bottlenecks")

    card_w = Inches(3.7)
    card_h = Inches(4.8)
    top_pos = Inches(1.8)

    # Card 1
    c1 = add_card(s2, Inches(0.8), top_pos, card_w, card_h, "1. Peak-Hour Rush", border_color=RGBColor(239, 68, 68))
    tf_c1 = c1.text_frame
    items_c1 = [
        "Massive queues during 15-minute lecture breaks.",
        "Manual chit-writing wastes 45-60 seconds per order.",
        "Cashier errors in tallying prices and taxes under rush."
    ]
    for it in items_c1:
        p = tf_c1.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # Card 2
    c2 = add_card(s2, Inches(4.8), top_pos, card_w, card_h, "2. Inventory Blindness", border_color=ACCENT_YELLOW)
    tf_c2 = c2.text_frame
    items_c2 = [
        "Students stand in line only to discover items are sold out.",
        "No real-time stock shields to prevent overselling.",
        "Kitchen staff lacks low-stock threshold warnings."
    ]
    for it in items_c2:
        p = tf_c2.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # Card 3
    c3 = add_card(s2, Inches(8.8), top_pos, card_w, card_h, "3. Accounting & Loyalty Gaps", border_color=ACCENT_CYAN)
    tf_c3 = c3.text_frame
    items_c3 = [
        "Paper receipts get lost, making daily auditing impossible.",
        "Zero incentives or loyalty perks for repeat student customers.",
        "Heavy cloud POS apps require expensive internet and database servers."
    ]
    for it in items_c3:
        p = tf_c3.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ============================================================
    # SLIDE 3: The Proposed Solution
    # ============================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_bg(s3)
    add_header(s3, "Our Solution", "Lightweight, Crash-Proof POS Engine in C")

    grid_w = Inches(5.6)
    grid_h = Inches(2.2)

    s3_cards = [
        (Inches(0.8), Inches(1.8), "Self-Service Ordering Terminal", "Intuitive terminal flow numbered 1 to n. Customers browse menus, add/remove items dynamically, and checkout in under 10 seconds.", ACCENT_CYAN),
        (Inches(6.9), Inches(1.8), "Automated Stock Shielding", "Inventory levels decrement in real-time. Items below 5 units display yellow warnings; zero-stock items display [SOLD OUT] and block orders.", ACCENT_YELLOW),
        (Inches(0.8), Inches(4.4), "Roll-Number Loyalty Engine", "Students enter their college roll number to earn 5% cashback on every order, redeemable as immediate cash discounts on their next meal.", ACCENT_GREEN),
        (Inches(6.9), Inches(4.4), "Zero-Dependency Architecture", "No web framework, no SQL databases, no heavy node modules. Native compiled C binary runs smoothly on any basic computer.", ACCENT_CYAN)
    ]

    for left, top, title, desc, col in s3_cards:
        c = add_card(s3, left, top, grid_w, grid_h, title, desc, border_color=col)

    # ============================================================
    # SLIDE 4: System Architecture & Modular Design
    # ============================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_bg(s4)
    add_header(s4, "System Architecture", "Modular C Engineering (.h & .c Separation)")

    mod_w = Inches(3.7)
    mod_h = Inches(4.8)

    # Module 1
    m1 = add_card(s4, Inches(0.8), Inches(1.8), mod_w, mod_h, "Header Contracts (include/)", border_color=ACCENT_CYAN)
    tf_m1 = m1.text_frame
    m1_points = [
        "models.h: Core structs (Item, CartItem, Cart, Student, Order)",
        "colors.h: Cross-platform ANSI color sequences & Windows console mode",
        "file_manager.h: File I/O function prototypes",
        "customer.h & admin.h: Business logic API contracts"
    ]
    for p_txt in m1_points:
        p = tf_m1.add_paragraph()
        p.text = "• " + p_txt
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # Module 2
    m2 = add_card(s4, Inches(4.8), Inches(1.8), mod_w, mod_h, "Logic Engines (src/)", border_color=ACCENT_GREEN)
    tf_m2 = m2.text_frame
    m2_points = [
        "main.c: Clean 3-option startup loop and process control",
        "customer.c: Dynamic cart allocation & loyalty cashback engine",
        "admin.c: Password-authenticated CRUD & sales reports",
        "ui_utils.c: ASCII formatting, receipt printing, and _getch() handlers"
    ]
    for p_txt in m2_points:
        p = tf_m2.add_paragraph()
        p.text = "• " + p_txt
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # Module 3
    m3 = add_card(s4, Inches(8.8), Inches(1.8), mod_w, mod_h, "Persistence Layer (data/)", border_color=ACCENT_YELLOW)
    tf_m3 = m3.text_frame
    m3_points = [
        "data/menu.dat: Binary storage of food catalog & stock",
        "data/sales.dat: Append-only ledger of completed tax invoices",
        "data/students.dat: Direct-access student loyalty balances",
        "Zero SQL Overhead: Direct byte serialization with fread/fwrite"
    ]
    for p_txt in m3_points:
        p = tf_m3.add_paragraph()
        p.text = "• " + p_txt
        p.font.size = Pt(11)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ============================================================
    # SLIDE 5: Memory Management Deep-Dive
    # ============================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_bg(s5)
    add_header(s5, "Low-Level CS Fundamentals", "Dynamic Heap Memory vs Fixed-Width Binary Layout")

    card_half_w = Inches(5.6)
    card_half_h = Inches(4.8)

    # Left: Dynamic Cart
    c_left = add_card(s5, Inches(0.8), Inches(1.8), card_half_w, card_half_h, "Dynamic Cart (malloc / realloc / free)", border_color=ACCENT_GREEN)
    tf_l = c_left.text_frame
    pts_left = [
        "Memory allocated on demand using malloc(initial_cap * sizeof(CartItem)).",
        "Geometric Expansion: When cart is full, capacity doubles via realloc():\n  new_cap = current_cap * 2",
        "Items shifted linearly during cart removal to avoid memory fragmentation.",
        "Zero Memory Leaks: Cart heap memory is strictly deallocated with free_cart() on checkout or cancellation."
    ]
    for pt in pts_left:
        p = tf_l.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # Right: Binary Struct Design
    c_right = add_card(s5, Inches(6.9), Inches(1.8), card_half_w, card_half_h, "Fixed-Width Binary Persistence", border_color=ACCENT_CYAN)
    tf_r = c_right.text_frame
    pts_right = [
        "Why no pointers in stored structs? Writing a pointer saves memory addresses that turn into garbage after program termination.",
        "Fixed-size arrays (char name[40]) ensure exact byte-level alignment across disk I/O.",
        "Direct Record Seeking: Uses fseek(fp, id * sizeof(Item), SEEK_SET) for O(1) in-place record updates.",
        "Soft Deletion: is_active flag allows removing items without invalidating historical sales receipts."
    ]
    for pt in pts_right:
        p = tf_r.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ============================================================
    # SLIDE 6: Smart Features & Innovation Highlights
    # ============================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_bg(s6)
    add_header(s6, "Hackathon Highlights", "Features That Make This Project Stand Out")

    f_w = Inches(5.6)
    f_h = Inches(2.2)

    features = [
        (Inches(0.8), Inches(1.8), "1. Dual S.No / ID Resolver", "Customers select food items using clean serial numbers 1 to n. The engine automatically maps the serial number to the internal product ID.", ACCENT_CYAN),
        (Inches(6.9), Inches(1.8), "2. Student Loyalty Cashback", "Every rupee spent earns 5% digital cashback in points (1 Point = Rs. 1). Students redeem points at checkout with instant subtotal deductions.", ACCENT_GREEN),
        (Inches(0.8), Inches(4.4), "3. Smart Combo-Offer Engine", "The engine inspects cart categories in real-time. If a student pairs any meal/snack with a beverage, an instant Rs. 10 combo discount applies.", ACCENT_YELLOW),
        (Inches(6.9), Inches(4.4), "4. Daily Sales & Best-Seller Analytics", "Admin reports aggregate gross turnover, GST tax liabilities, and identify the #1 most popular dish sold during peak hours.", ACCENT_CYAN)
    ]
    for left, top, title, desc, col in features:
        add_card(s6, left, top, f_w, f_h, title, desc, border_color=col)

    # ============================================================
    # SLIDE 7: Robustness & Defensive Programming
    # ============================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_bg(s7)
    add_header(s7, "Engineering Excellence", "Defensive Programming & Bug-Proofing")

    r_w = Inches(3.7)
    r_h = Inches(4.8)

    # Col 1
    r1 = add_card(s7, Inches(0.8), Inches(1.8), r_w, r_h, "Input Sanitization", border_color=ACCENT_CYAN)
    tf_r1 = r1.text_frame
    r1_items = [
        "Strict scanf() return value verification.",
        "Automatic stdin buffer clearing with while(getchar() != '\\n') prevents infinite input loops.",
        "Numeric bound validation on item serial numbers and quantities."
    ]
    for it in r1_items:
        p = tf_r1.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # Col 2
    r2 = add_card(s7, Inches(4.8), Inches(1.8), r_w, r_h, "Smooth Terminal UI", border_color=ACCENT_GREEN)
    tf_r2 = r2.text_frame
    r2_items = [
        "Replaced fragile double-getchar pauses with native Windows _getch().",
        "Screen advances instantly on any single keypress.",
        "Password masking (* characters) protects admin credentials from shoulder surfing."
    ]
    for it in r2_items:
        p = tf_r2.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # Col 3
    r3 = add_card(s7, Inches(8.8), Inches(1.8), r_w, r_h, "File System Safety", border_color=ACCENT_YELLOW)
    tf_r3 = r3.text_frame
    r3_items = [
        "Self-Healing Data Layer: _mkdir('data') creates directories automatically if missing.",
        "Auto-seeding default menu & students on first launch.",
        "Safe binary appending ensures sales ledgers are never overwritten."
    ]
    for it in r3_items:
        p = tf_r3.add_paragraph()
        p.text = "• " + it
        p.font.size = Pt(12)
        p.font.color.rgb = TEXT_MUTED
        p.space_before = Pt(8)

    # ============================================================
    # SLIDE 8: Live Demonstration & Workflow
    # ============================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_bg(s8)
    add_header(s8, "System Walkthrough", "Live Operational Workflow (Terminal & Billing)")

    flow_w = Inches(2.7)
    flow_h = Inches(4.8)

    steps = [
        (Inches(0.8), "Step 1: Auth / ID", "Enter Roll No (e.g. 2026CSE001) or choose GUEST. System immediately loads your loyalty point balance.", ACCENT_CYAN),
        (Inches(3.8), "Step 2: Add Items", "Browse numbered menu (1 to n). Select item and quantity. Dynamic cart expands; stock decrements.", ACCENT_GREEN),
        (Inches(6.8), "Step 3: Discounts", "System auto-detects combos (Rs. 10 off) and prompts to redeem loyalty cashback points.", ACCENT_YELLOW),
        (Inches(9.8), "Step 4: Invoice", "Select UPI/Cash/Card. Prints GST-compliant receipt and logs transaction to sales.dat.", ACCENT_CYAN)
    ]
    for left, title, desc, col in steps:
        add_card(s8, left, Inches(1.8), flow_w, flow_h, title, desc, border_color=col)

    # ============================================================
    # SLIDE 9: Future Roadmap
    # ============================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_bg(s9)
    add_header(s9, "Future Enhancements", "Scalability & Next Iterations")

    road_w = Inches(5.6)
    road_h = Inches(2.2)

    roadmap = [
        (Inches(0.8), Inches(1.8), "RFID / NFC Student Card Tap", "Integrate USB smart card readers so students can tap their physical college ID cards for instant zero-touch authentication.", ACCENT_CYAN),
        (Inches(6.9), Inches(1.8), "Kitchen Display System (KDS)", "Add a TCP/IP socket server in C to broadcast newly placed orders in real-time to kitchen preparation screens.", ACCENT_GREEN),
        (Inches(0.8), Inches(4.4), "Dynamic QR Code Generation", "Generate UPI payment QR codes directly in the terminal using ASCII blocks or thermal receipt printers.", ACCENT_YELLOW),
        (Inches(6.9), Inches(4.4), "Multi-Counter Concurrency", "Implement multi-threading with mutex locks (pthread) to support multiple POS terminals accessing one central datastore.", ACCENT_CYAN)
    ]
    for left, top, title, desc, col in roadmap:
        add_card(s9, left, top, road_w, road_h, title, desc, border_color=col)

    # ============================================================
    # SLIDE 10: Conclusion & Q&A
    # ============================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_bg(s10)

    # Accent bar
    b10 = s10.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.8), Inches(1.2), Inches(0.08))
    b10.fill.solid()
    b10.fill.fore_color.rgb = ACCENT_GREEN
    b10.line.fill.background()

    tb10 = s10.shapes.add_textbox(Inches(0.8), Inches(2.1), Inches(11.5), Inches(4.5))
    tf10 = tb10.text_frame
    tf10.word_wrap = True

    p_end_badge = tf10.paragraphs[0]
    p_end_badge.text = "SUMMARY & CONCLUSION"
    p_end_badge.font.size = Pt(13)
    p_end_badge.font.bold = True
    p_end_badge.font.color.rgb = ACCENT_CYAN
    p_end_badge.font.name = "Segoe UI"

    p_end_title = tf10.add_paragraph()
    p_end_title.text = "Thank You!\nQuestions & Live Demonstration"
    p_end_title.font.size = Pt(40)
    p_end_title.font.bold = True
    p_end_title.font.color.rgb = TEXT_LIGHT
    p_end_title.font.name = "Segoe UI"
    p_end_title.space_before = Pt(8)

    p_end_sub = tf10.add_paragraph()
    p_end_sub.text = "GitHub Repository: https://github.com/vanshraajkapoor88-afk/smart-canteen-billing-system\nBuilt with Standard C99  |  Ready for Live Evaluation"
    p_end_sub.font.size = Pt(15)
    p_end_sub.font.color.rgb = TEXT_MUTED
    p_end_sub.font.name = "Segoe UI"
    p_end_sub.space_before = Pt(16)

    output_path = "Smart_Canteen_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to {output_path}")

if __name__ == "__main__":
    create_presentation()
