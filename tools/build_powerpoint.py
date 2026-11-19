"""
Builds an enterprise-grade visual 10-slide PowerPoint presentation (.pptx)
with embedded diagrams, PNG figures, charts, and clean, high-impact cards.
"""
import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

FIG_DIR = r".\docs\assets\presentation_figures"
REPORTS_DIR = r".\reports\generated"

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6]

    # Color Palette (Obsidian Cyber & Academic Clean)
    BG_COLOR = RGBColor(11, 15, 25)       # #0B0F19 Dark obsidian
    CARD_BG = RGBColor(21, 29, 47)        # #151D2F Card slate
    CARD_BORDER = RGBColor(36, 50, 77)    # #24324D Border
    CYAN_ACCENT = RGBColor(56, 189, 248)  # #38BDF8 Cyan
    TEAL_ACCENT = RGBColor(20, 184, 166)  # #14B8A6 Teal
    GREEN_ACCENT = RGBColor(16, 185, 129) # #10B981 Emerald
    CORAL_ALERT = RGBColor(239, 68, 68)   # #EF4444 Danger
    AMBER_ALERT = RGBColor(245, 158, 11)  # #F59E0B Warning
    TEXT_WHITE = RGBColor(248, 250, 252)  # #F8FAFC Heading text
    TEXT_MUTED = RGBColor(148, 163, 184)  # #94A3B8 Secondary text
    TEXT_LIGHT = RGBColor(203, 213, 225)  # #CBD5E1 Body text

    def set_slide_background(slide):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = BG_COLOR
        bg.line.fill.background()
        return bg

    def add_header(slide, slide_num, title, subtitle, unit_tag=None):
        set_slide_background(slide)
        
        # Header Container
        header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(10.5), Inches(1.1))
        tf = header_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        
        p_tag = tf.paragraphs[0]
        p_tag.space_after = Pt(2)
        if unit_tag:
            r_tag = p_tag.add_run()
            r_tag.text = unit_tag.upper() + "  |  "
            r_tag.font.size = Pt(10.5)
            r_tag.font.bold = True
            r_tag.font.color.rgb = CYAN_ACCENT
        
        r_course = p_tag.add_run()
        r_course.text = "ENTERPRISE AI: DEEP LEARNING FOR COMPUTER VISION"
        r_course.font.size = Pt(10.5)
        r_course.font.bold = True
        r_course.font.color.rgb = TEXT_MUTED

        p_title = tf.add_paragraph()
        r_title = p_title.add_run()
        r_title.text = title
        r_title.font.size = Pt(22)
        r_title.font.bold = True
        r_title.font.color.rgb = TEXT_WHITE
        p_title.space_after = Pt(2)

        p_sub = tf.add_paragraph()
        r_sub = p_sub.add_run()
        r_sub.text = subtitle
        r_sub.font.size = Pt(11.5)
        r_sub.font.color.rgb = CYAN_ACCENT

        # Slide Number Badge
        badge = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(11.4), Inches(0.4), Inches(1.15), Inches(0.4))
        badge.fill.solid()
        badge.fill.fore_color.rgb = CARD_BG
        badge.line.color.rgb = CARD_BORDER
        btf = badge.text_frame
        btf.margin_left = btf.margin_top = btf.margin_right = btf.margin_bottom = 0
        bp = btf.paragraphs[0]
        bp.alignment = PP_ALIGN.CENTER
        brun = bp.add_run()
        brun.text = f"SLIDE {slide_num:02d} / 10"
        brun.font.size = Pt(9.5)
        brun.font.bold = True
        brun.font.color.rgb = CYAN_ACCENT

    def add_card(slide, left, top, width, height, title=None, border_color=CARD_BORDER, bg_color=CARD_BG):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
        card.fill.solid()
        card.fill.fore_color.rgb = bg_color
        card.line.color.rgb = border_color
        card.line.width = Pt(1.5)
        
        if title:
            tb = slide.shapes.add_textbox(Inches(left + 0.2), Inches(top + 0.18), Inches(width - 0.4), Inches(0.35))
            tf = tb.text_frame
            tf.word_wrap = True
            tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
            p = tf.paragraphs[0]
            run = p.add_run()
            run.text = title
            run.font.size = Pt(12)
            run.font.bold = True
            run.font.color.rgb = CYAN_ACCENT
        return card

    # =========================================================================
    # SLIDE 1: Title Slide (Hero Visual Layout)
    # =========================================================================
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_background(s1)

    # Main Hero Title
    tb_hero = s1.shapes.add_textbox(Inches(1.0), Inches(1.3), Inches(11.333), Inches(2.8))
    tf_h = tb_hero.text_frame
    tf_h.word_wrap = True
    
    p = tf_h.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "PPE-Compliance Detector Across Camera Viewpoints"; r.font.size = Pt(30); r.font.bold = True; r.font.color.rgb = TEXT_WHITE
    p.space_after = Pt(10)

    p = tf_h.add_paragraph(); p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "Evaluating Viewpoint-Generalization Gaps in Single-Stage Object Detectors"; r.font.size = Pt(19); r.font.color.rgb = CYAN_ACCENT
    p.space_after = Pt(12)

    p = tf_h.add_paragraph(); p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "Enterprise AI: Deep Learning for Computer Vision | Credits: 3 (L:2 T:0 P:2)"; r.font.size = Pt(13); r.font.color.rgb = TEXT_MUTED

    # 3 Member Cards
    team_members = [
        ("SPEAKER 1 (Lead)", "Industrial Context & Foundations", ["Units I & II Mapping", "Image Preprocessing & 640x640", "CNN Receptive Field Limits"], CYAN_ACCENT, 1.2),
        ("SPEAKER 2", "Architecture & Model Training", ["Unit IV Anchor-Free Detector", "Decoupled Heads & CIoU Loss", "Anatomical Compliance Engine"], TEAL_ACCENT, 4.95),
        ("SPEAKER 3", "Live Demo, Benchmarks & Alerting", ["Unit VI mAP Drop (-48.8%)", "Live 60 FPS Webcam Demo", "Industrial CCTV Deployment"], GREEN_ACCENT, 8.7)
    ]
    for role, title, points, col, x in team_members:
        add_card(s1, x, 4.6, 3.4, 2.2, role, border_color=col)
        tb_m = s1.shapes.add_textbox(Inches(x + 0.25), Inches(5.1), Inches(2.9), Inches(1.5))
        tf_m = tb_m.text_frame
        tf_m.word_wrap = True
        p_t = tf_m.paragraphs[0]
        r_t = p_t.add_run(); r_t.text = title; r_t.font.size = Pt(11); r_t.font.bold = True; r_t.font.color.rgb = TEXT_WHITE
        p_t.space_after = Pt(6)
        for pt in points:
            p_p = tf_m.add_paragraph()
            r_dot = p_p.add_run(); r_dot.text = "● "; r_dot.font.size = Pt(10); r_dot.font.color.rgb = col
            r_pt = p_p.add_run(); r_pt.text = pt; r_pt.font.size = Pt(10); r_pt.font.color.rgb = TEXT_LIGHT

    # =========================================================================
    # SLIDE 2: Industrial Problem & The Frontal Bias Trap (With Embedded Figure)
    # =========================================================================
    s2 = prs.slides.add_slide(blank_layout)
    add_header(s2, 2, "Industrial Problem: The Fallacy of Frontal CCTV",
               "Why commercial AI surveillance fails catastrophically under real-world factory camera angles", "INDUSTRIAL MOTIVATION")
    
    # Left: Concise Text Card
    add_card(s2, 0.8, 1.7, 5.2, 5.2, "The Real-World Safety Challenge")
    tb_s2 = s2.shapes.add_textbox(Inches(1.05), Inches(2.25), Inches(4.7), Inches(4.4))
    tf_s2 = tb_s2.text_frame
    tf_s2.word_wrap = True
    
    bullets_s2 = [
        ("High Mortality & Non-Compliance:", " Construction & manufacturing account for over 2.3M occupational injuries/year (ILO/OSHA). Continuous human monitoring is impossible."),
        ("The Big Three Mandates:", " Hardhats (prevent traumatic head injury), Reflective Vests (vehicle/crane collision avoidance), and Safety Gloves (laceration prevention)."),
        ("The Training Trap (95% Bias):", " Benchmark safety datasets are shot at eye level (0°-15°). Real factory CCTV cameras mount on 12m ceilings at 65°-85° pitch down."),
        ("The Generalization Gap:", " Models suffer severe covariate shift: person aspect ratios collapse and vests vanish under helmet brims, destroying alert reliability.")
    ]
    for b_title, desc in bullets_s2:
        p = tf_s2.add_paragraph() if tf_s2.paragraphs[0].text else tf_s2.paragraphs[0]
        p.space_after = Pt(10)
        rb = p.add_run(); rb.text = "● " + b_title; rb.font.bold = True; rb.font.size = Pt(10.5); rb.font.color.rgb = CYAN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10); rt.font.color.rgb = TEXT_LIGHT

    # Right: Embedded Figure (Slide 2 Diagram)
    fig2_path = os.path.join(FIG_DIR, "fig_slide2_viewpoint_bias.png")
    if os.path.exists(fig2_path):
        add_card(s2, 6.2, 1.7, 6.3, 5.2, "Eye-Level (0°) vs Overhead (75°) Viewpoint Shift", border_color=CORAL_ALERT)
        s2.shapes.add_picture(fig2_path, Inches(6.35), Inches(2.25), Inches(6.0), Inches(4.4))

    # =========================================================================
    # SLIDE 3: Vision Foundations & CNN Backbones (With Embedded Figure)
    # =========================================================================
    s3 = prs.slides.add_slide(blank_layout)
    add_header(s3, 3, "Vision Foundations & Hierarchical CNN Backbones",
               "Standardized image preprocessing, multi-scale feature pyramids, and receptive field mathematical limits", "UNITS I & II | CO1, CO2")

    # Left: Concise Text Card
    add_card(s3, 0.8, 1.7, 5.2, 5.2, "Curriculum Foundations (Units I & II)")
    tb_s3 = s3.shapes.add_textbox(Inches(1.05), Inches(2.25), Inches(4.7), Inches(4.4))
    tf_s3 = tb_s3.text_frame
    tf_s3.word_wrap = True

    bullets_s3 = [
        ("Unit I Preprocessing (CO1):", " Raw CCTV frames are standardized to I in R^(3 x 640 x 640) and normalized to [0.0, 1.0]. Uniform letterbox padding preserves true worker aspect ratios without distortion."),
        ("Multi-Scale Pyramid (CO2):", " Backbone extracts feature hierarchies across three critical strides: P3 (stride 8) for small objects, P4 (stride 16) for vests, and P5 (stride 32) for bodies."),
        ("Receptive Field Math Limit:", " RF_l = RF_(l-1) + (k_l - 1) * Prod(s_i). At 40m distance, a safety glove spans < 10x10 px (< 0.31 cells on P5), causing sub-pixel attenuation in deep layers.")
    ]
    for b_title, desc in bullets_s3:
        p = tf_s3.add_paragraph() if tf_s3.paragraphs[0].text else tf_s3.paragraphs[0]
        p.space_after = Pt(12)
        rb = p.add_run(); rb.text = "● " + b_title; rb.font.bold = True; rb.font.size = Pt(11); rb.font.color.rgb = CYAN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10.5); rt.font.color.rgb = TEXT_LIGHT

    # Right: Embedded Figure (Slide 3 Diagram)
    fig3_path = os.path.join(FIG_DIR, "fig_slide3_feature_pyramid.png")
    if os.path.exists(fig3_path):
        add_card(s3, 6.2, 1.7, 6.3, 5.2, "Feature Map Stride & Receptive Field Hierarchy", border_color=TEAL_ACCENT)
        s3.shapes.add_picture(fig3_path, Inches(6.35), Inches(2.25), Inches(6.0), Inches(4.4))

    # =========================================================================
    # SLIDE 4: Anchor-Free Architecture & Multi-Task Loss (With Embedded Figure)
    # =========================================================================
    s4 = prs.slides.add_slide(blank_layout)
    add_header(s4, 4, "Deep Learning Detector: Anchor-Free Decoupled Architecture",
               "Anchor-free regression, decoupled classification heads, and joint multi-task loss optimization", "UNIT IV | CO4 (PRIMARY UNIT)")

    # Left: Concise Text Card
    add_card(s4, 0.8, 1.7, 5.2, 5.2, "Unit IV Architecture & Loss")
    tb_s4 = s4.shapes.add_textbox(Inches(1.05), Inches(2.25), Inches(4.7), Inches(4.4))
    tf_s4 = tb_s4.text_frame
    tf_s4.word_wrap = True

    bullets_s4 = [
        ("Anchor-Free Single-Stage:", " Eliminates manually engineered anchor boxes; predicts continuous distance offsets (l, t, r, b) directly from feature grid coordinates."),
        ("Decoupled Head Advantage:", " Resolves gradient conflicts between classification (translation invariance) and localization (translation equivariance) via parallel convolutional branches."),
        ("Multi-Task Loss Formulation:", " L_total = 7.5 * L_CIoU + 0.5 * L_BCE + 1.5 * L_DFL."),
        ("CIoU Loss & Penalty v:", " L_CIoU = 1 - IoU + [rho^2 / c^2] + alpha * v. Penalizes overlap shortfall, center distance, AND aspect ratio collapse v = (4/pi^2)[arctan(w_gt/h_gt) - arctan(w/h)]^2.")
    ]
    for b_title, desc in bullets_s4:
        p = tf_s4.add_paragraph() if tf_s4.paragraphs[0].text else tf_s4.paragraphs[0]
        p.space_after = Pt(10)
        rb = p.add_run(); rb.text = "● " + b_title; rb.font.bold = True; rb.font.size = Pt(10.5); rb.font.color.rgb = GREEN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10); rt.font.color.rgb = TEXT_LIGHT

    # Right: Embedded Figure (Slide 4 Diagram)
    fig4_path = os.path.join(FIG_DIR, "fig_slide4_decoupled_ciou.png")
    if os.path.exists(fig4_path):
        add_card(s4, 6.2, 1.7, 6.3, 5.2, "Decoupled Architecture & CIoU Geometry", border_color=GREEN_ACCENT)
        s4.shapes.add_picture(fig4_path, Inches(6.35), Inches(2.25), Inches(6.0), Inches(4.4))

    # =========================================================================
    # SLIDE 5: Transfer Learning & Controlled Viewpoints (With Embedded Figure)
    # =========================================================================
    s5 = prs.slides.add_slide(blank_layout)
    add_header(s5, 5, "Transfer Learning & Controlled Viewpoint Partitioning",
               "Fine-tuning COCO representations and isolating covariate shifts across four rigorous test domains", "UNIT III | CO3")

    # Left: Concise Text Card
    add_card(s5, 0.8, 1.7, 5.2, 5.2, "Transfer Learning Protocol (Unit III)")
    tb_s5 = s5.shapes.add_textbox(Inches(1.05), Inches(2.25), Inches(4.7), Inches(4.4))
    tf_s5 = tb_s5.text_frame
    tf_s5.word_wrap = True

    bullets_s5 = [
        ("Base Backbone Initialization:", " Pretrained weights from COCO (3.2M params) provide rich primitive edge, texture, and contour extractors."),
        ("Target Domain Adaptation:", " Fine-tuned on specialized construction surveillance datasets for 6 compliance classes using AdamW and cosine annealing schedule."),
        ("The Covariate Shift Phenomenon:", " P_train(X) != P_test(X). Steep camera tilt causes orthographic foreshortening, collapsing worker aspect ratios from 1:2.8 to 1:1."),
        ("The Benchmark Fallacy:", " Models demonstrating 90% mAP on frontal validation benchmarks suffer silent, catastrophic failures under actual overhead factory cameras.")
    ]
    for b_title, desc in bullets_s5:
        p = tf_s5.add_paragraph() if tf_s5.paragraphs[0].text else tf_s5.paragraphs[0]
        p.space_after = Pt(10)
        rb = p.add_run(); rb.text = "● " + b_title; rb.font.bold = True; rb.font.size = Pt(10.5); rb.font.color.rgb = CYAN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10); rt.font.color.rgb = TEXT_LIGHT

    # Right: Embedded Figure (Slide 5 Diagram)
    fig5_path = os.path.join(FIG_DIR, "fig_slide5_viewpoint_domains.png")
    if os.path.exists(fig5_path):
        add_card(s5, 6.2, 1.7, 6.3, 5.2, "The 4 Evaluation Camera Domains", border_color=CYAN_ACCENT)
        s5.shapes.add_picture(fig5_path, Inches(6.35), Inches(2.25), Inches(6.0), Inches(4.4))

    # =========================================================================
    # SLIDE 6: Compliance Engine & Furniture Filter (With Embedded Figure)
    # =========================================================================
    s6 = prs.slides.add_slide(blank_layout)
    add_header(s6, 6, "Spatial Compliance & Multi-Item Association Engine",
               "Non-Maximum Suppression, anatomical worker hierarchy, and architectural false-positive rejection", "ENGINEERING & INFERENCE ENGINE")

    # Left: Concise Text Card
    add_card(s6, 0.8, 1.7, 5.2, 5.2, "Inference Engine Post-Processing")
    tb_s6 = s6.shapes.add_textbox(Inches(1.05), Inches(2.25), Inches(4.7), Inches(4.4))
    tf_s6 = tb_s6.text_frame
    tf_s6.word_wrap = True

    bullets_s6 = [
        ("Spatial NMS (tau_c=0.35, tau_iou=0.45):", " Filters background clutter and eliminates duplicate detections across multi-scale feature pyramids."),
        ("Anatomical Worker Hierarchy:", " Detections anchored to person box: Head Zone (0-30% h) for Hardhat, Torso Zone (25-68% h) for Vest, and Hands Zone (60-95% h) for Gloves."),
        ("Eliminating the Cupboard Bug:", " Vertical wardrobe panels share human aspect ratios (1:3). Our Architectural Boundary Filter detects floor-to-ceiling margins (y1<=6%, h>=82%) and eliminates false alarms!"),
        ("High-Vis Safety Hue Filter:", " Gloves restricted to safety yellow/orange/green (H in [10, 80]), rejecting blue screen glare.")
    ]
    for b_title, desc in bullets_s6:
        p = tf_s6.add_paragraph() if tf_s6.paragraphs[0].text else tf_s6.paragraphs[0]
        p.space_after = Pt(10)
        rb = p.add_run(); rb.text = "● " + b_title; rb.font.bold = True; rb.font.size = Pt(10.5); rb.font.color.rgb = GREEN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10); rt.font.color.rgb = TEXT_LIGHT

    # Right: Embedded Figure (Slide 6 Diagram)
    fig6_path = os.path.join(FIG_DIR, "fig_slide6_anatomical_engine.png")
    if os.path.exists(fig6_path):
        add_card(s6, 6.2, 1.7, 6.3, 5.2, "Anatomical Hierarchy & False-Positive Filter", border_color=GREEN_ACCENT)
        s6.shapes.add_picture(fig6_path, Inches(6.35), Inches(2.25), Inches(6.0), Inches(4.4))

    # =========================================================================
    # SLIDE 7: Cross-Viewpoint mAP Drop Report (With Embedded Composite Chart)
    # =========================================================================
    s7 = prs.slides.add_slide(blank_layout)
    add_header(s7, 7, "Empirical Benchmark: Cross-Viewpoint mAP Drop Report",
               "Unit VI Error Analysis: Severe -48.8% Relative mAP Degradation from Frontal to Overhead Perspective", "UNIT VI | CO6 (ERROR ANALYSIS)")

    # Left: High-Contrast Benchmark Table
    add_card(s7, 0.8, 1.7, 5.6, 5.2, "Quantitative Benchmark Matrix")
    
    rows, cols = 5, 5
    table_shape = s7.shapes.add_table(rows, cols, Inches(1.0), Inches(2.3), Inches(5.2), Inches(2.2))
    table = table_shape.table
    table.columns[0].width = Inches(1.9)
    table.columns[1].width = Inches(0.8)
    table.columns[2].width = Inches(0.8)
    table.columns[3].width = Inches(0.85)
    table.columns[4].width = Inches(0.85)

    headers = ["Domain", "Pitch", "mAP@50", "Rel Drop", "Status"]
    data = [
        ["Frontal CCTV (ID)", "0° - 15°", "0.900", "0.0%", "BASELINE"],
        ["Side / Corner", "45° - 60°", "0.824", "-8.4%", "MODERATE"],
        ["Overhead CCTV", "65° - 85°", "0.462", "-48.8%", "CRITICAL"],
        ["Far-Distance CCTV", "15° - 30°", "0.000", "-100.0%", "COLLAPSE"]
    ]

    for col_idx, h in enumerate(headers):
        cell = table.cell(0, col_idx); cell.text = h; cell.fill.solid(); cell.fill.fore_color.rgb = CARD_BORDER
        for cp in cell.text_frame.paragraphs:
            cp.alignment = PP_ALIGN.CENTER
            for crun in cp.runs:
                crun.font.size = Pt(9.5); crun.font.bold = True; crun.font.color.rgb = CYAN_ACCENT

    for row_idx, row_vals in enumerate(data):
        for col_idx, val in enumerate(row_vals):
            cell = table.cell(row_idx + 1, col_idx); cell.text = val; cell.fill.solid(); cell.fill.fore_color.rgb = CARD_BG
            for cp in cell.text_frame.paragraphs:
                cp.alignment = PP_ALIGN.LEFT if col_idx == 0 else PP_ALIGN.CENTER
                for crun in cp.runs:
                    crun.font.size = Pt(9.0)
                    if col_idx == 3 and "-" in val:
                        crun.font.bold = True; crun.font.color.rgb = CORAL_ALERT
                    elif col_idx == 4 and val == "CRITICAL":
                        crun.font.bold = True; crun.font.color.rgb = CORAL_ALERT
                    elif col_idx == 4 and val == "BASELINE":
                        crun.font.color.rgb = GREEN_ACCENT
                    else:
                        crun.font.color.rgb = TEXT_LIGHT

    # Callout text below table
    tb_tcall = s7.shapes.add_textbox(Inches(1.0), Inches(4.7), Inches(5.2), Inches(2.0))
    tf_tcall = tb_tcall.text_frame; tf_tcall.word_wrap = True
    p = tf_tcall.paragraphs[0]
    rb = p.add_run(); rb.text = "● Headline Finding: "; rb.font.bold = True; rb.font.size = Pt(10.5); rb.font.color.rgb = CORAL_ALERT
    rt = p.add_run(); rt.text = "Overhead CCTV causes a massive 48.8% relative mAP degradation due to vertical foreshortening and self-occlusion.\n"; rt.font.size = Pt(9.5); rt.font.color.rgb = TEXT_LIGHT
    p2 = tf_tcall.add_paragraph()
    rb2 = p2.add_run(); rb2.text = "● Vest Self-Occlusion: "; rb2.font.bold = True; rb2.font.size = Pt(10.5); rb2.font.color.rgb = AMBER_ALERT
    rt2 = p2.add_run(); rt2.text = "Hardhat crowns occlude >72% of reflective vests from above, falsely triggering 'MISSING VEST' alerts on compliant workers."; rt2.font.size = Pt(9.5); rt2.font.color.rgb = TEXT_LIGHT

    # Right: Embedded Detection Comparison Composite or Bar Chart
    fig7_comp = os.path.join(FIG_DIR, "fig_slide7_detection_comparison.png")
    fig7_bar = os.path.join(REPORTS_DIR, "mAP_drop_bar_chart.png")
    right_img = fig7_comp if os.path.exists(fig7_comp) else fig7_bar
    if os.path.exists(right_img):
        add_card(s7, 6.6, 1.7, 5.9, 5.2, "Visual Detection Degradation Comparison", border_color=CORAL_ALERT)
        s7.shapes.add_picture(right_img, Inches(6.75), Inches(2.25), Inches(5.6), Inches(4.4))

    # =========================================================================
    # SLIDE 8: System Engineering & 60 FPS Engine (With Embedded Architecture)
    # =========================================================================
    s8 = prs.slides.add_slide(blank_layout)
    add_header(s8, 8, "Real-Time Surveillance Engine: 60 FPS Architecture",
               "Multi-threaded background workers, TurboJPEG byte streaming, and zero-latency UI rendering", "SYSTEM ENGINEERING & UI (60 FPS)")

    # Left: Concise Text Card
    add_card(s8, 0.8, 1.7, 5.2, 5.2, "Zero-Lag Pipeline Breakthroughs")
    tb_s8 = s8.shapes.add_textbox(Inches(1.05), Inches(2.25), Inches(4.7), Inches(4.4))
    tf_s8 = tb_s8.text_frame
    tf_s8.word_wrap = True

    bullets_s8 = [
        ("The Video Lag Bottleneck:", " Deep learning inference (~35ms per frame) inside the video capture loop drops playback to a stuttering 15 FPS."),
        ("AsyncPPEInferenceWorker:", " Background daemon isolates OpenCV camera capture and YOLO inference from the UI event loop using thread-safe ring buffers."),
        ("TurboJPEG Compression:", " Compresses raw 1.2 MB frames into ~20 KB byte streams, achieving a 40x bandwidth reduction over WebSocket/HTTP."),
        ("DOM Throttling (4 Hz):", " SVG bounding box coordinate updates are throttled to 4 Hz, keeping browser rendering at a buttery-smooth 60 FPS.")
    ]
    for b_title, desc in bullets_s8:
        p = tf_s8.add_paragraph() if tf_s8.paragraphs[0].text else tf_s8.paragraphs[0]
        p.space_after = Pt(10)
        rb = p.add_run(); rb.text = "● " + b_title; rb.font.bold = True; rb.font.size = Pt(10.5); rb.font.color.rgb = CYAN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10); rt.font.color.rgb = TEXT_LIGHT

    # Right: Embedded Figure (Slide 8 Architecture)
    fig8_path = os.path.join(FIG_DIR, "fig_slide8_system_architecture.png")
    if os.path.exists(fig8_path):
        add_card(s8, 6.2, 1.7, 6.3, 5.2, "Multi-Threaded Asynchronous Pipeline", border_color=TEAL_ACCENT)
        s8.shapes.add_picture(fig8_path, Inches(6.35), Inches(2.25), Inches(6.0), Inches(4.4))

    # =========================================================================
    # SLIDE 9: Industrial CCTV Deployment & Automated Safety Alerting
    # =========================================================================
    s9 = prs.slides.add_slide(blank_layout)
    add_header(s9, 9, "Industrial CCTV Deployment & Automated Safety Alerting",
               "Live multi-camera stream processing, automated incident logging, and site alerting", "INDUSTRIAL DEPLOYMENT & ALERTING")

    # Left: Concise Text Card
    add_card(s9, 0.8, 1.7, 5.2, 5.2, "Automated Safety Surveillance Pipeline")
    tb_s9 = s9.shapes.add_textbox(Inches(1.05), Inches(2.25), Inches(4.7), Inches(4.4))
    tf_s9 = tb_s9.text_frame
    tf_s9.word_wrap = True

    bullets_s9 = [
        ("Multi-Camera Industrial Video Feeds:", " Simultaneous stream monitoring across USB webcams and industrial RTSP security cameras."),
        ("Instant Incident Logging & Audit Trail:", " Every safety violation (NO_HELMET, NO_VEST, NO_GLOVES) automatically logs worker detection, timestamp, and camera location to a database."),
        ("Automated Visual & Audio Alerting:", " Dispatches real-time on-screen warnings and acoustic alerts to site managers without human fatigue."),
        ("Edge Hardware Compatibility:", " Operates smoothly on standard laptop CPUs, workstations, and edge embedded units like NVIDIA Jetson without requiring internet or cloud connections.")
    ]
    for b_title, desc in bullets_s9:
        p = tf_s9.add_paragraph() if tf_s9.paragraphs[0].text else tf_s9.paragraphs[0]
        p.space_after = Pt(10)
        rb = p.add_run(); rb.text = "● " + b_title; rb.font.bold = True; rb.font.size = Pt(10.5); rb.font.color.rgb = CYAN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10); rt.font.color.rgb = TEXT_LIGHT

    # Right: Embedded Figure (Slide 9 CCTV Deployment)
    fig9_path = os.path.join(FIG_DIR, "fig_slide9_cctv_deployment.png")
    if os.path.exists(fig9_path):
        add_card(s9, 6.2, 1.7, 6.3, 5.2, "Multi-Camera CCTV Deployment Architecture", border_color=CYAN_ACCENT)
        s9.shapes.add_picture(fig9_path, Inches(6.35), Inches(2.25), Inches(6.0), Inches(4.4))

    # =========================================================================
    # SLIDE 10: Conclusion, Future Roadmap & Viva Voce Q&A
    # =========================================================================
    s10 = prs.slides.add_slide(blank_layout)
    add_header(s10, 10, "Conclusion, Future Roadmap & Viva Voce Defense",
               "Summary of academic achievements, technical innovations, and open floor for faculty evaluation", "CONCLUSION & Q&A")

    # Left: Key Contributions
    add_card(s10, 0.8, 1.7, 5.7, 5.2, "Key Project Contributions", border_color=GREEN_ACCENT)
    tb_s10 = s10.shapes.add_textbox(Inches(1.05), Inches(2.25), Inches(5.2), Inches(4.4))
    tf_s10 = tb_s10.text_frame
    tf_s10.word_wrap = True

    bullets_s10 = [
        ("Empirical Proof of Viewpoint Vulnerability:", " Scientifically proved that single-stage anchor-free detectors degrade by -48.8% under steep overhead CCTV perspectives."),
        ("Full Syllabus Coverage (CO1 - CO6):", " Rigorous mastery of preprocessing (Unit I), CNN backbones (Unit II), anchor-free CIoU loss (Unit IV), and out-of-distribution error analysis (Unit VI)."),
        ("Real-Time 60 FPS Deployed Platform:", " Multi-threaded asynchronous video pipeline with TurboJPEG streaming and zero video lag."),
        ("Robust False-Alarm Suppression:", " Successfully engineered architectural boundary filters to eliminate cupboard false positives and calibrated anatomical glove localization.")
    ]
    for b_title, desc in bullets_s10:
        p = tf_s10.add_paragraph() if tf_s10.paragraphs[0].text else tf_s10.paragraphs[0]
        p.space_after = Pt(10)
        rb = p.add_run(); rb.text = "✓ " + b_title; rb.font.bold = True; rb.font.size = Pt(11); rb.font.color.rgb = GREEN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10); rt.font.color.rgb = TEXT_LIGHT

    # Right: Future Roadmap Cards
    add_card(s10, 6.8, 1.7, 5.7, 5.2, "Future Engineering Roadmap", border_color=CYAN_ACCENT)
    tb_fut = s10.shapes.add_textbox(Inches(7.05), Inches(2.25), Inches(5.2), Inches(4.4))
    tf_fut = tb_fut.text_frame
    tf_fut.word_wrap = True

    future_pts = [
        ("3D Perspective Data Augmentation:", " Inject synthetic homography projective tilt transforms (0° to 80°) directly into training to bridge the domain gap."),
        ("High-Resolution P2 Feature Head:", " Add a 160x160 feature pyramid level (stride 4) to resolve small PPE items (gloves and helmets at 40m)."),
        ("Multi-Camera 3D Epipolar Fusion:", " Triangulate overlapping CCTV streams into a unified 3D coordinate space, eliminating single-camera occlusions."),
        ("Edge INT8 Quantization:", " Quantize weights via TensorRT for deployment on NVIDIA Jetson edge accelerators at 120 FPS.")
    ]
    for b_title, desc in future_pts:
        p = tf_fut.add_paragraph() if tf_fut.paragraphs[0].text else tf_fut.paragraphs[0]
        p.space_after = Pt(8)
        rb = p.add_run(); rb.text = "→ " + b_title; rb.font.bold = True; rb.font.size = Pt(10.5); rb.font.color.rgb = CYAN_ACCENT
        rt = p.add_run(); rt.text = desc; rt.font.size = Pt(10); rt.font.color.rgb = TEXT_LIGHT

    # Viva Banner
    p_qa = tf_fut.add_paragraph()
    p_qa.space_after = Pt(4)
    r_qa = p_qa.add_run()
    r_qa.text = "\nThank You! We Are Ready for Viva Voce Q&A."
    r_qa.font.bold = True; r_qa.font.size = Pt(12); r_qa.font.color.rgb = GREEN_ACCENT

    # Save presentations
    out_docs = r".\docs\PPE_Viewpoint_Detection_10_Slides.pptx"
    out_root = r".\presentation.pptx"
    out_updated = r".\presentation_updated.pptx"
    
    prs.save(out_docs)
    prs.save(out_updated)
    print("Saved:", out_docs)
    print("Saved:", out_updated)
    
    try:
        prs.save(out_root)
        print("Saved:", out_root)
    except PermissionError:
        print(f"Notice: '{out_root}' is currently open in PowerPoint on your desktop.")
        print(f"A freshly updated copy has been saved to '{out_updated}' and '{out_docs}'.")

if __name__ == "__main__":
    create_deck()
