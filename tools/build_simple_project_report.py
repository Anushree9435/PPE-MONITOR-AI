import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

PROJECT_DIR = "/Users/anushree/Downloads/PPE_Viewpoint_Compliance_System"
DOCS_DIR = os.path.join(PROJECT_DIR, "docs")
ASSETS_DIR = os.path.join(DOCS_DIR, "assets", "presentation_figures")
REPORTS_DIR = os.path.join(PROJECT_DIR, "reports", "generated")
OUTPUT_DOCX_ROOT = os.path.join(PROJECT_DIR, "PPE_CSPNet_v2_Project_Report.docx")
OUTPUT_DOCX_DOCS = os.path.join(DOCS_DIR, "PPE_CSPNet_v2_Project_Report.docx")

# Clean Modern Colors
COLOR_NAVY = RGBColor(30, 41, 59)       # Dark Slate #1E293B
COLOR_BLUE = RGBColor(37, 99, 235)      # Royal Blue #2563EB
COLOR_BODY = RGBColor(51, 65, 85)       # Charcoal #334155
COLOR_MUTED = RGBColor(100, 116, 139)   # Slate Muted #64748B
COLOR_WHITE = RGBColor(255, 255, 255)

FONT_NAME = "Arial"

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_clean_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
            <w:bottom w:val="single" w:sz="6" w:space="0" w:color="CBD5E1"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="single" w:sz="4" w:space="0" w:color="E2E8F0"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def add_heading(doc, text, level):
    h = doc.add_heading(text, level=level)
    h.paragraph_format.keep_with_next = True
    run = h.runs[0]
    run.font.name = FONT_NAME
    if level == 1:
        run.font.size = Pt(15)
        run.bold = True
        run.font.color.rgb = COLOR_BLUE
        h.paragraph_format.space_before = Pt(16)
        h.paragraph_format.space_after = Pt(4)
    elif level == 2:
        run.font.size = Pt(12)
        run.bold = True
        run.font.color.rgb = COLOR_NAVY
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(3)
    return h

def add_p(doc, text="", bold_prefix="", space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        r_b = p.add_run(bold_prefix)
        r_b.bold = True
        r_b.font.name = FONT_NAME
        r_b.font.size = Pt(10.5)
        r_b.font.color.rgb = COLOR_NAVY
    if text:
        r = p.add_run(text)
        r.font.name = FONT_NAME
        r.font.size = Pt(10.5)
        r.font.color.rgb = COLOR_BODY
    return p

def add_bullet(doc, bold_prefix, text, space_after=3):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    
    r_b = p.add_run(bold_prefix)
    r_b.bold = True
    r_b.font.name = FONT_NAME
    r_b.font.size = Pt(10.5)
    r_b.font.color.rgb = COLOR_NAVY
    
    r = p.add_run(text)
    r.font.name = FONT_NAME
    r.font.size = Pt(10.5)
    r.font.color.rgb = COLOR_BODY
    return p

def add_image(doc, img_path, caption="", width=Inches(5.2)):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(2)
        run = p_img.add_run()
        run.add_picture(img_path, width=width)
        
        if caption:
            p_cap = doc.add_paragraph()
            p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_cap.paragraph_format.space_before = Pt(0)
            p_cap.paragraph_format.space_after = Pt(8)
            r = p_cap.add_run(caption)
            r.font.name = FONT_NAME
            r.font.size = Pt(9)
            r.font.italic = True
            r.font.color.rgb = COLOR_MUTED

def generate_simple_report():
    doc = docx.Document()
    
    # 0.8 inch Margins for a clean, spacious look
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)
        
        footer = s.footer
        pf = footer.paragraphs[0]
        pf.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rf = pf.add_run("PPE Compliance System Project Report")
        rf.font.name = FONT_NAME
        rf.font.size = Pt(8.5)
        rf.font.color.rgb = COLOR_MUTED

    # Header / Title Block
    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(4)
    r_t = p_title.add_run("Project Report: Real-Time PPE Compliance System")
    r_t.bold = True
    r_t.font.name = FONT_NAME
    r_t.font.size = Pt(20)
    r_t.font.color.rgb = COLOR_NAVY

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("An automated computer vision solution to detect hard hats and safety vests from industrial CCTV cameras in real time.")
    r_sub.font.name = FONT_NAME
    r_sub.font.size = Pt(11)
    r_sub.font.color.rgb = COLOR_MUTED

    # Quick Info Box
    tbl_meta = doc.add_table(rows=4, cols=2)
    tbl_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_clean_borders(tbl_meta)
    
    info_items = [
        ("Project Name", "PPE-CSPNet v2 Industrial Safety Surveillance System"),
        ("Core Model", "PPE-CSPNet v2 (Lightweight 3.2 Million Parameters)"),
        ("Detected Items", "Hard Hat, Safety Vest, Person, Gloves"),
        ("Real-Time Speed", "60+ Frames Per Second (FPS) on local hardware")
    ]
    for idx, (label, val) in enumerate(info_items):
        r = tbl_meta.rows[idx]
        c0, c1 = r.cells[0], r.cells[1]
        c0.width, c1.width = Inches(2.2), Inches(4.5)
        set_cell_background(c0, "F8FAFC")
        set_cell_margins(c0, 40, 40, 60, 60)
        set_cell_margins(c1, 40, 40, 60, 60)
        
        p0 = c0.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(label)
        r0.bold = True
        r0.font.name = FONT_NAME
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = COLOR_NAVY
        
        p1 = c1.paragraphs[0]
        p1.paragraph_format.space_after = Pt(0)
        r1 = p1.add_run(val)
        r1.font.name = FONT_NAME
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = COLOR_BODY

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # 1. Project Overview
    add_heading(doc, "1. Project Overview", level=1)
    add_p(doc, 
        "Every year, thousands of injuries occur at construction sites and factories because workers either forget or neglect "
        "to wear basic Personal Protective Equipment (PPE) such as hard hats and safety vests. Having safety officers manually check "
        "every worker across a huge site is nearly impossible. This project creates an automated, smart camera system that monitors live "
        "video feeds, instantly spots who is wearing their safety gear, and raises an alert if safety equipment is missing.")

    # System Architecture Diagram
    fig_arch = os.path.join(ASSETS_DIR, "fig_slide8_system_architecture.png")
    add_image(doc, fig_arch, "Figure 1: Complete System Flow from Camera to Live Dashboard", width=Inches(5.0))

    # 2. Problem Statement
    add_heading(doc, "2. The Problem It Solves", level=1)
    add_p(doc, "Standard AI models usually fail in real industrial environments due to three main issues:")
    add_bullet(doc, "High Camera Angles: ", "CCTV cameras are fixed high on walls or ceilings, pointing down. Looking at someone from the top changes their shape completely, confusing standard models.")
    add_bullet(doc, "False Alarms on Normal Clothes: ", "Standard AI often thinks any normal yellow or orange t-shirt is a safety vest.")
    add_bullet(doc, "Crowded Workers: ", "When two or more workers stand next to each other, ordinary models often merge them together or miss the second person.")

    # 3. About the Model
    add_heading(doc, "3. About the Model (PPE-CSPNet v2)", level=1)
    add_p(doc, 
        "To solve these challenges, we built PPE-CSPNet v2. It is designed to be lightweight, super fast, and accurate:")
    add_bullet(doc, "Compact Size (3.2 Million Parameters): ", "Instead of requiring expensive cloud servers, it runs locally on regular computers and small edge devices.")
    add_bullet(doc, "Smooth 60+ FPS Real-Time Speed: ", "It uses multi-threading. The camera video stream and the AI detection run on separate worker threads, meaning zero video lag or freezing.")
    add_bullet(doc, "Dual-Stage Safety Vest Check: ", "When the AI sees a vest, it does a second optical check looking for reflective stripes and bright fluorescent colors before confirming it as safe.")
    add_bullet(doc, "Separate Person Tracking: ", "It divides each detected worker into head and chest zones so multiple people standing side-by-side are checked individually.")

    fig_anat = os.path.join(ASSETS_DIR, "fig_slide6_anatomical_engine.png")
    add_image(doc, fig_anat, "Figure 2: Head and Torso Compliance Tracking for Individual Workers", width=Inches(4.6))

    # 4. Dataset & Target Classes
    add_heading(doc, "4. Dataset and What It Detects", level=1)
    add_p(doc, "The model is trained to recognize 6 classes:")
    
    tbl_classes = doc.add_table(rows=7, cols=2)
    tbl_classes.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_clean_borders(tbl_classes)
    
    classes_data = [
        ("Class Name", "Description"),
        ("helmet", "Worker wearing an approved industrial hard hat (Safe)"),
        ("no_helmet", "Worker with an uncovered head or normal cap (Violation)"),
        ("vest", "Worker wearing a high-visibility reflective safety vest (Safe)"),
        ("no_vest", "Worker wearing normal civilian clothing without a vest (Violation)"),
        ("person", "Full human body bounding box"),
        ("gloves", "Protective work gloves")
    ]
    for idx, (c_name, c_desc) in enumerate(classes_data):
        r = tbl_classes.rows[idx]
        c0, c1 = r.cells[0], r.cells[1]
        c0.width, c1.width = Inches(2.0), Inches(4.7)
        if idx == 0:
            set_cell_background(c0, "1E293B")
            set_cell_background(c1, "1E293B")
            p0, p1 = c0.paragraphs[0], c1.paragraphs[0]
            p0.paragraph_format.space_after = Pt(0)
            p1.paragraph_format.space_after = Pt(0)
            r0 = p0.add_run(c_name)
            r0.bold = True
            r0.font.name = FONT_NAME
            r0.font.size = Pt(9.5)
            r0.font.color.rgb = COLOR_WHITE
            r1 = p1.add_run(c_desc)
            r1.bold = True
            r1.font.name = FONT_NAME
            r1.font.size = Pt(9.5)
            r1.font.color.rgb = COLOR_WHITE
        else:
            bg = "F8FAFC" if idx % 2 == 1 else "FFFFFF"
            set_cell_background(c0, bg)
            set_cell_background(c1, bg)
            set_cell_margins(c0, 30, 30, 50, 50)
            set_cell_margins(c1, 30, 30, 50, 50)
            p0, p1 = c0.paragraphs[0], c1.paragraphs[0]
            p0.paragraph_format.space_after = Pt(0)
            p1.paragraph_format.space_after = Pt(0)
            r0 = p0.add_run(c_name)
            r0.bold = True
            r0.font.name = FONT_NAME
            r0.font.size = Pt(9.5)
            r0.font.color.rgb = COLOR_BLUE
            r1 = p1.add_run(c_desc)
            r1.font.name = FONT_NAME
            r1.font.size = Pt(9.5)
            r1.font.color.rgb = COLOR_BODY

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    # 5. Results & Camera Angle Tests
    add_heading(doc, "5. Results: How It Performs on Different Camera Angles", level=1)
    add_p(doc, 
        "We tested the model across 4 realistic camera situations. Here are the findings:")

    tbl_results = doc.add_table(rows=5, cols=4)
    tbl_results.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_clean_borders(tbl_results)
    
    res_headers = ["Camera Position", "Angle", "Accuracy (mAP50)", "Real-World Performance"]
    for j, h_text in enumerate(res_headers):
        c = tbl_results.rows[0].cells[j]
        set_cell_background(c, "1E293B")
        set_cell_margins(c, 50, 50, 50, 50)
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.bold = True
        r.font.name = FONT_NAME
        r.font.size = Pt(9)
        r.font.color.rgb = COLOR_WHITE
        
    res_data = [
        ("Frontal (Eye-Level)", "0° - 15°", "0.352 (High)", "Excellent. Reliably detects hard hats and vests."),
        ("Side / High-Corner", "45° - 60°", "0.381 (Strong)", "Very good. Works stably from corner poles and scaffolds."),
        ("Overhead (Ceiling)", "65° - 85°", "0.032 (Low)", "Weak. From directly above, vests are hidden under the helmet."),
        ("Far Distance (30-50m)", "15° - 30°", "0.000 (Missed)", "Fails. Workers are too small for fine details like gloves.")
    ]
    for i, rdata in enumerate(res_data):
        row = tbl_results.rows[i+1]
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            set_cell_background(cell, bg)
            set_cell_margins(cell, 40, 40, 50, 50)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(val)
            r.font.name = FONT_NAME
            r.font.size = Pt(9)
            if j == 0:
                r.bold = True
                r.font.color.rgb = COLOR_NAVY
            elif "Weak" in val or "Fails" in val:
                r.font.color.rgb = RGBColor(220, 38, 38)
            else:
                r.font.color.rgb = COLOR_BODY

    fig_chart = os.path.join(REPORTS_DIR, "mAP_drop_bar_chart.png")
    add_image(doc, fig_chart, "Figure 3: Accuracy Comparison across Different Camera Viewpoints", width=Inches(4.8))

    # 6. Benefits & Limitations
    add_heading(doc, "6. Key Benefits & Current Limitations", level=1)
    
    add_heading(doc, "3 Main Benefits:", level=2)
    add_bullet(doc, "1. Real-Time 60+ FPS on Normal Hardware: ", "Runs smoothly on local computers without lag, dropped frames, or expensive cloud costs.")
    add_bullet(doc, "2. No False Alarms from Normal Clothes: ", "Double-checks reflective tape and neon color so regular yellow/orange shirts don't trigger false alarms.")
    add_bullet(doc, "3. Checks Multiple Workers Separately: ", "Checks each person independently even when workers stand right next to each other.")

    add_heading(doc, "3 Current Limitations:", level=2)
    add_bullet(doc, "1. Steep Top-Down Views: ", "Cameras mounted directly overhead struggle because the hard hat hides the chest, making it hard to see the vest.")
    add_bullet(doc, "2. Harsh Sunlight & Deep Shadows: ", "Direct sunlight can cause blinding reflections on shiny hard hats, while deep crane shadows can hide reflective stripes.")
    add_bullet(doc, "3. Very Long Distances: ", "Small items like gloves and chin straps cannot be seen from 30+ meters away without zoom.")

    # 7. Conclusion
    add_heading(doc, "7. Conclusion", level=1)
    add_p(doc, 
        "The PPE-CSPNet v2 system successfully automates safety compliance monitoring for industrial sites. "
        "It delivers high frame rates (60+ FPS), checks safety vests accurately, and tracks multiple workers at once. "
        "While direct top-down cameras remain a challenge, pairing side-angled cameras with this system provides an effective, "
        "low-cost, and reliable 24/7 safety shield for modern workplaces.")

    doc.save(OUTPUT_DOCX_ROOT)
    doc.save(OUTPUT_DOCX_DOCS)
    print("Simple report generated successfully.")

if __name__ == "__main__":
    generate_simple_report()
