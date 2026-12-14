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

OUTPUT_DOCX = os.path.join(DOCS_DIR, "PPE_CSPNet_v2_Architecture_Document.docx")
OUTPUT_DOCX_ROOT = os.path.join(PROJECT_DIR, "PPE_CSPNet_v2_Architecture_Document.docx")
OUTPUT_MD = os.path.join(DOCS_DIR, "ARCHITECTURE_SPEC.md")

COLOR_NAVY = RGBColor(15, 23, 42)
COLOR_BLUE = RGBColor(30, 58, 138)
COLOR_BODY = RGBColor(39, 39, 42)
COLOR_MUTED = RGBColor(82, 82, 91)
COLOR_WHITE = RGBColor(255, 255, 255)
FONT_NAME = "Calibri"

def set_cell_margins(cell, top=60, bottom=60, left=90, right=90):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_table_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="8" w:space="0" w:color="1E3A8A"/>
            <w:bottom w:val="single" w:sz="8" w:space="0" w:color="1E3A8A"/>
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
    r = h.runs[0]
    r.font.name = FONT_NAME
    if level == 1:
        r.font.size = Pt(16)
        r.bold = True
        r.font.color.rgb = COLOR_BLUE
        h.paragraph_format.space_before = Pt(18)
        h.paragraph_format.space_after = Pt(6)
    elif level == 2:
        r.font.size = Pt(13)
        r.bold = True
        r.font.color.rgb = COLOR_NAVY
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
    elif level == 3:
        r.font.size = Pt(11)
        r.bold = True
        r.font.color.rgb = COLOR_BLUE
        h.paragraph_format.space_before = Pt(8)
        h.paragraph_format.space_after = Pt(2)
    return h

def add_p(doc, text="", bold_prefix="", italic_prefix="", space_after=5):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = FONT_NAME
        rb.font.size = Pt(10.5)
        rb.font.color.rgb = COLOR_NAVY
    if italic_prefix:
        ri = p.add_run(italic_prefix)
        ri.italic = True
        ri.font.name = FONT_NAME
        ri.font.size = Pt(10.5)
        ri.font.color.rgb = COLOR_MUTED
    if text:
        r = p.add_run(text)
        r.font.name = FONT_NAME
        r.font.size = Pt(10.5)
        r.font.color.rgb = COLOR_BODY
    return p

def add_bullet(doc, bold_prefix, text):
    p = doc.add_paragraph(style='List Bullet')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    rb = p.add_run(bold_prefix)
    rb.bold = True
    rb.font.name = FONT_NAME
    rb.font.size = Pt(10.5)
    rb.font.color.rgb = COLOR_NAVY
    r = p.add_run(text)
    r.font.name = FONT_NAME
    r.font.size = Pt(10.5)
    r.font.color.rgb = COLOR_BODY
    return p

def add_figure(doc, img_path, caption):
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(2)
        r_img = p_img.add_run()
        r_img.add_picture(img_path, width=Inches(5.4))
        
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(0)
        p_cap.paragraph_format.space_after = Pt(10)
        r = p_cap.add_run(caption)
        r.font.name = FONT_NAME
        r.font.size = Pt(9)
        r.font.italic = True
        r.font.color.rgb = COLOR_MUTED

def add_callout(doc, title, text):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    cell = tbl.cell(0, 0)
    cell.width = Inches(6.6)
    set_cell_background(cell, "F8FAFC")
    set_cell_margins(cell, top=100, bottom=100, left=140, right=140)
    
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = parse_xml(f'''
        <w:tcBorders {nsdecls("w")}>
            <w:top w:val="none"/>
            <w:left w:val="single" w:sz="18" w:space="0" w:color="1E3A8A"/>
            <w:bottom w:val="none"/>
            <w:right w:val="none"/>
        </w:tcBorders>
    ''')
    tcPr.append(tcBorders)
    
    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    rt = p.add_run(f"System Specification: {title}\n")
    rt.bold = True
    rt.font.name = FONT_NAME
    rt.font.size = Pt(10.5)
    rt.font.color.rgb = COLOR_BLUE
    
    rb = p.add_run(text)
    rb.font.name = FONT_NAME
    rb.font.size = Pt(10)
    rb.font.color.rgb = COLOR_BODY

def build_architecture_doc():
    doc = docx.Document()
    
    for s in doc.sections:
        s.top_margin = Inches(0.8)
        s.bottom_margin = Inches(0.8)
        s.left_margin = Inches(0.8)
        s.right_margin = Inches(0.8)
        
        footer = s.footer
        pf = footer.paragraphs[0]
        pf.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        rf = pf.add_run("PPE-CSPNet v2 System Architecture Document | Confidential")
        rf.font.name = FONT_NAME
        rf.font.size = Pt(8.5)
        rf.font.color.rgb = COLOR_MUTED

    # Cover Header
    p_top = doc.add_paragraph()
    p_top.paragraph_format.space_before = Pt(12)
    p_top.paragraph_format.space_after = Pt(2)
    r_top = p_top.add_run("SOFTWARE ARCHITECTURE & SYSTEM DESIGN SPECIFICATION")
    r_top.bold = True
    r_top.font.name = FONT_NAME
    r_top.font.size = Pt(11)
    r_top.font.color.rgb = COLOR_BLUE

    p_title = doc.add_paragraph()
    p_title.paragraph_format.space_before = Pt(0)
    p_title.paragraph_format.space_after = Pt(6)
    r_title = p_title.add_run("PPE-CSPNet v2: Real-Time Industrial Safety Surveillance System")
    r_title.bold = True
    r_title.font.name = FONT_NAME
    r_title.font.size = Pt(22)
    r_title.font.color.rgb = COLOR_NAVY

    p_sub = doc.add_paragraph()
    p_sub.paragraph_format.space_before = Pt(0)
    p_sub.paragraph_format.space_after = Pt(14)
    r_sub = p_sub.add_run("Comprehensive Technical Blueprint: Neural Network Topology, Dual-Stage Optical Verification (EN ISO 20471), Spatial Disentanglement Engine, and Asynchronous Edge Multi-Threading.")
    r_sub.font.name = FONT_NAME
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    r_sub.font.color.rgb = COLOR_MUTED

    # System Overview Graphic
    fig_sys = os.path.join(ASSETS_DIR, "fig_slide8_system_architecture.png")
    add_figure(doc, fig_sys, "Figure 1: High-Level System Architecture and Multi-Threaded Streaming Pipeline")

    # Table of Core System Metadata
    tbl_meta = doc.add_table(rows=6, cols=2)
    tbl_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_meta)
    
    meta_specs = [
        ("System Name", "PPE-CSPNet v2 Industrial Safety Surveillance System"),
        ("Model Parameter Count", "3.2 Million Trainable Weights (Edge Optimized)"),
        ("Inference Throughput", "60+ FPS Real-Time Multi-Threaded Processing (8.1 ms Latency)"),
        ("Optical Verification Standard", "EN ISO 20471 High-Visibility Photometric & Morphological Compliance"),
        ("Spatial Engine", "Hierarchical Anatomical Cranial & Thoracic Disentanglement"),
        ("Deployment Target", "Edge Microcomputers (NVIDIA Jetson, Intel NUC) & Standard Workstation GPUs")
    ]
    for idx, (k, v) in enumerate(meta_specs):
        r = tbl_meta.rows[idx]
        c0, c1 = r.cells[0], r.cells[1]
        c0.width, c1.width = Inches(2.4), Inches(4.2)
        set_cell_background(c0, "F8FAFC")
        set_cell_margins(c0, 40, 40, 60, 60)
        set_cell_margins(c1, 40, 40, 60, 60)
        p0, p1 = c0.paragraphs[0], c1.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        p1.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(k)
        r0.bold = True
        r0.font.name = FONT_NAME
        r0.font.size = Pt(9.5)
        r0.font.color.rgb = COLOR_NAVY
        r1 = p1.add_run(v)
        r1.font.name = FONT_NAME
        r1.font.size = Pt(9.5)
        r1.font.color.rgb = COLOR_BODY

    # 1. Executive Architectural Overview
    add_heading(doc, "1. Executive Architectural Overview", level=1)
    add_p(doc, 
        "The PPE-CSPNet v2 system is an autonomous cyber-physical computer vision framework engineered for real-time monitoring "
        "of occupational Personal Protective Equipment (PPE) compliance across high-risk industrial facilities. Industrial CCTV cameras "
        "are commonly deployed on high structural towers, gantry cranes, and perimeter scaffolding at steep downward angles (45° to 85°). "
        "Traditional object detectors fail under these conditions due to perspective foreshortening, high false alarm rates from bright civilian clothing, "
        "and Non-Maximum Suppression (NMS) dropouts in dense crowds.")
    
    add_p(doc, 
        "The architecture is structured into four decoupled layers: (1) Ingestion & Frame Preprocessing, (2) Deep Neural Feature Extraction & Proposal, "
        "(3) Optical Verification & Spatial Disentanglement, and (4) Asynchronous Telemetry & Compliance Auditing.")

    # 2. Ingestion & Preprocessing
    add_heading(doc, "2. Data Ingestion & Preprocessing Layer", level=1)
    add_bullet(doc, "Multi-Protocol Ingestion: ", "Supports native RTSP / H.264 IP surveillance streams, pre-recorded MP4/AVI video files, and USB/CSI local camera sensors via OpenCV.")
    add_bullet(doc, "Letterbox Resizing: ", "Maintains aspect ratio fidelity by padding non-square frames to a uniform 640 × 640 input resolution with constant neutral gray padding (RGB 114, 114, 114).")
    add_bullet(doc, "Normalization & Color Conversion: ", "Converts raw BGR uint8 pixel intensities to normalized floating-point tensors in range [0.0, 1.0] formatted as BCHW (Batch, Channels, Height, Width).")

    # 3. Model Architecture
    add_heading(doc, "3. Deep Neural Model Architecture (PPE-CSPNet v2)", level=1)
    add_p(doc, 
        "The core detection engine is powered by PPE-CSPNet v2, parameterized with 3.2 million trainable weights to achieve the optimal "
        "balance between high spatial feature discriminability and sub-10 ms execution latency on edge hardware.")

    fig_fpn = os.path.join(ASSETS_DIR, "fig_slide3_feature_pyramid.png")
    add_figure(doc, fig_fpn, "Figure 2: PPE-CSPNet v2 Multi-Scale Feature Hierarchy and Bidirectional PAN-FPN Aggregation")

    add_heading(doc, "3.1 Feature Extraction Hierarchy (Backbone)", level=2)
    add_p(doc, "For an input image I in R^(3 × 640 × 640):")
    add_bullet(doc, "Stem: ", "A strided 3 × 3 convolution reducing spatial dimensions to 320 × 320 with stride 2.")
    add_bullet(doc, "Stage 1 (Stride 4): ", "Feature resolution 160 × 160, 64 channels, processing shallow edges and textural gradients.")
    add_bullet(doc, "Stage 2 (P3, Stride 8): ", "Feature resolution 80 × 80, 128 channels. Receptive field tailored for small objects: hard hats, distant heads, and protective gloves.")
    add_bullet(doc, "Stage 3 (P4, Stride 16): ", "Feature resolution 40 × 40, 256 channels. Receptive field tailored for medium objects: safety vests and torso regions.")
    add_bullet(doc, "Stage 4 (P5, Stride 32): ", "Feature resolution 20 × 20, 512 channels. High-level semantic context for full-body worker detection.")

    add_heading(doc, "3.2 Feature Aggregation Neck (PANet / FPN)", level=2)
    add_bullet(doc, "Top-Down Context Pathway: ", "Transports high-level invariant semantics from P5 down to P3 using bilinear 2× upsampling and lateral concatenation.")
    add_bullet(doc, "Bottom-Up Localization Pathway: ", "Transports fine-grained spatial boundaries and edge contours from P3 up to P5 via strided convolutions, enabling accurate hard hat crown segmentation.")

    fig_ciou = os.path.join(ASSETS_DIR, "fig_slide4_decoupled_ciou.png")
    add_figure(doc, fig_ciou, "Figure 3: Decoupled Detection Head and Complete Intersection over Union (CIoU) Regression Loss")

    add_heading(doc, "3.3 Decoupled Anchor-Free Detection Head", level=2)
    add_p(doc, 
        "Conventional vision models share convolutional weights across classification and bounding box regression. However, spatial localization "
        "requires translational equivariance, whereas semantic classification demands spatial invariance. PPE-CSPNet v2 splits these objectives into "
        "independent 3 × 3 convolutional pathways at each spatial scale:")
    add_bullet(doc, "Classification Branch: ", "Outputs class probability logits across K = 6 categories (helmet, no_helmet, vest, no_vest, gloves, person).")
    add_bullet(doc, "Regression Branch: ", "Predicts continuous normalized spatial offsets (left, top, right, bottom) from the grid cell anchor.")

    add_callout(doc, "Multi-Task Loss Formulation",
                "L_total = λ_box · L_CIoU + λ_cls · L_BCE + λ_dfl · L_DFL\n\n"
                "where λ_box = 7.5, λ_cls = 0.5, λ_dfl = 1.5.\n"
                "L_CIoU optimizes spatial overlap, normalized Euclidean center distance, and aspect ratio consistency simultaneously.")

    # 4. Optical Verification
    add_heading(doc, "4. Dual-Stage Optical Safety Vest Verification Engine (EN ISO 20471)", level=1)
    add_p(doc, 
        "To eliminate civilian false alarms caused by normal yellow, orange, or lime garments, the system enforces a secondary verification stage "
        "aligned with European Standard EN ISO 20471:")
    add_bullet(doc, "Stage 1 (Neural Proposal): ", "Deep network proposes candidate bounding box with probability P(vest) ≥ 0.40.")
    add_bullet(doc, "Stage 2A (HSV Chromaticity Bounds): ", "Cropped thorax patch is evaluated in HSV color space: 25° ≤ H ≤ 45° for high-vis fluorescent yellow, Saturation ≥ 120, Value ≥ 140.")
    add_bullet(doc, "Stage 2B (Retro-Reflective Morphology): ", "Applies adaptive Otsu luminance thresholding paired with a horizontal structuring element K = [1 × 15] to extract retro-reflective glass-bead tape contours. If both optical markers are absent, the proposal is demoted.")

    # 5. Spatial Disentanglement
    add_heading(doc, "5. Multi-Person Spatial Disentanglement Engine", level=1)
    add_p(doc, 
        "When workers gather in close proximity, standard NMS often suppresses adjacent bounding boxes, causing secondary personnel to be dropped entirely. "
        "The anatomical compliance engine implements hierarchical sub-zoning:")

    fig_anat = os.path.join(ASSETS_DIR, "fig_slide6_anatomical_engine.png")
    add_figure(doc, fig_anat, "Figure 4: Anatomical Cranial and Thoracic Anchor Extraction for Overlapping Workers")

    add_bullet(doc, "Cranial Sub-Zone (B_cran): ", "Upper 20% vertical region of the detected person box: [x1, y1, x2, y1 + 0.20·h].")
    add_bullet(doc, "Thoracic Sub-Zone (B_thor): ", "Middle 45% vertical region of the detected person box: [x1, y1 + 0.20·h, x2, y1 + 0.65·h].")
    add_bullet(doc, "Isolated Compliance Audit: ", "Hard hats and safety vests are matched to individual worker anchors via normalized centroid containment, allowing Person 1 (safe) and adjacent Person 2 (violating) to be audited independently.")

    # 6. Asynchronous Edge Multi-Threading
    add_heading(doc, "6. Asynchronous Edge Multi-Threading Pipeline", level=1)
    add_p(doc, 
        "To eliminate video stutter and buffer overflows, the AsyncPPEInferenceWorker decouples the execution loop into three independent threads:")
    add_bullet(doc, "Thread 1 (RTSP Capture Worker): ", "Continuously decodes camera frames at native hardware FPS, pushing the freshest frame into a thread-safe circular memory queue (buffer size = 2).")
    add_bullet(doc, "Thread 2 (Deep Tensor Inference Worker): ", "Consumes the latest frame, runs FP16 forward inference, and applies decoupled head parsing and optical verification.")
    add_bullet(doc, "Thread 3 (Telemetry & UI Renderer): ", "Renders compliance bounding boxes, violation counters, and live telemetry badges at 60+ FPS without blocking video acquisition.")

    # 7. Hardware Deployment
    add_heading(doc, "7. Edge Hardware Deployment Topology", level=1)
    
    tbl_hw = doc.add_table(rows=4, cols=4)
    tbl_hw.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_hw)
    
    hw_headers = ["Platform Hardware", "Inference Precision", "Latency", "Throughput"]
    for j, h in enumerate(hw_headers):
        c = tbl_hw.rows[0].cells[j]
        set_cell_background(c, "1E3A8A")
        set_cell_margins(c, 50, 50, 60, 60)
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.name = FONT_NAME
        r.font.size = Pt(9)
        r.font.color.rgb = COLOR_WHITE
        
    hw_rows = [
        ("NVIDIA GeForce RTX 3060", "FP16 (TensorRT)", "8.1 ms", "124 FPS (Multi-stream)"),
        ("Apple M2 Pro (Metal MPS)", "FP32 (PyTorch)", "13.8 ms", "72 FPS (Real-time)"),
        ("NVIDIA Jetson Orin Nano (8GB)", "FP16 (TensorRT)", "17.2 ms", "58 FPS (Edge Appliance)")
    ]
    for i, rdata in enumerate(hw_rows):
        row = tbl_hw.rows[i+1]
        bg = "F8FAFC" if i % 2 == 1 else "FFFFFF"
        for j, val in enumerate(rdata):
            c = row.cells[j]
            set_cell_background(c, bg)
            set_cell_margins(c, 40, 40, 60, 60)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = FONT_NAME
            r.font.size = Pt(9)
            if j == 0:
                r.bold = True
                r.font.color.rgb = COLOR_NAVY
            else:
                r.font.color.rgb = COLOR_BODY

    # 8. Storage & Auditing
    add_heading(doc, "8. Storage, Telemetry & Compliance Auditing", level=1)
    add_bullet(doc, "Real-Time Telemetry: ", "Live heads-up display overlay rendering worker compliance rate, total personnel detected, and active violation badges.")
    add_bullet(doc, "Automated Snapshot Archiving: ", "When a violation occurs (e.g. missing hard hat), an uncompressed JPEG crop is timestamped and saved into reports/violations/.")
    add_bullet(doc, "CSV / Database Auditing: ", "Logs timestamp, camera ID, person ID, hard hat status, and safety vest status to an immutable audit ledger for OSHA compliance verification.")

    doc.save(OUTPUT_DOCX)
    doc.save(OUTPUT_DOCX_ROOT)
    print("Architecture Word Document compiled successfully.")

if __name__ == "__main__":
    build_architecture_doc()
