import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

PROJECT_DIR = "/Users/anushree/Downloads/PPE_Viewpoint_Compliance_System"
DOCS_DIR = os.path.join(PROJECT_DIR, "docs")
OUTPUT_DOCX_ROOT = os.path.join(PROJECT_DIR, "PPE_CSPNet_v2_Rewritten_Paper.docx")
OUTPUT_DOCX_DOCS = os.path.join(DOCS_DIR, "PPE_CSPNet_v2_Rewritten_Paper.docx")

FONT_NAME = "Times New Roman"

def set_cell_margins(cell, top=50, bottom=50, left=70, right=70):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def set_table_ieee_borders(table):
    tblPr = table._tbl.tblPr
    borders = parse_xml(f'''
        <w:tblBorders {nsdecls("w")}>
            <w:top w:val="single" w:sz="12" w:space="0" w:color="000000"/>
            <w:bottom w:val="single" w:sz="12" w:space="0" w:color="000000"/>
            <w:left w:val="none"/>
            <w:right w:val="none"/>
            <w:insideH w:val="single" w:sz="6" w:space="0" w:color="000000"/>
            <w:insideV w:val="none"/>
        </w:tblBorders>
    ''')
    tblPr.append(borders)

def make_two_column_section(section):
    sectPr = section._sectPr
    cols = sectPr.xpath('./w:cols')
    if cols:
        cols[0].set(qn('w:num'), '2')
        cols[0].set(qn('w:space'), '300')
    else:
        cols_elem = OxmlElement('w:cols')
        cols_elem.set(qn('w:num'), '2')
        cols_elem.set(qn('w:space'), '300')
        sectPr.append(cols_elem)

def add_level1_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text.upper())
    r.font.name = FONT_NAME
    r.font.size = Pt(10)
    r.bold = True
    return p

def add_level2_heading(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    r.font.name = FONT_NAME
    r.font.size = Pt(10)
    r.italic = True
    return p

def add_body(doc, text="", first_indent=True, bold_prefix="", italic_prefix=""):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.0
    if first_indent:
        p.paragraph_format.first_line_indent = Inches(0.18)
        
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = FONT_NAME
        rb.font.size = Pt(10)
        
    if italic_prefix:
        ri = p.add_run(italic_prefix)
        ri.italic = True
        ri.font.name = FONT_NAME
        ri.font.size = Pt(10)
        
    if text:
        r = p.add_run(text)
        r.font.name = FONT_NAME
        r.font.size = Pt(10)
    return p

def add_table_header(doc, tbl_roman, title_text):
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(8)
    p1.paragraph_format.space_after = Pt(1)
    p1.paragraph_format.keep_with_next = True
    r1 = p1.add_run(f"TABLE {tbl_roman}")
    r1.font.name = FONT_NAME
    r1.font.size = Pt(8.5)
    r1.bold = True
    
    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(3)
    p2.paragraph_format.keep_with_next = True
    r2 = p2.add_run(title_text.upper())
    r2.font.name = FONT_NAME
    r2.font.size = Pt(8)

def add_equation(doc, eq_text, eq_num):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.0
    r_eq = p.add_run(f"{eq_text}     ({eq_num})")
    r_eq.font.name = FONT_NAME
    r_eq.font.size = Pt(9.5)
    r_eq.font.italic = True

def build_word_doc():
    doc = docx.Document()
    
    # ISO A4 Setup
    s1 = doc.sections[0]
    s1.page_width = Inches(8.27)
    s1.page_height = Inches(11.69)
    s1.top_margin = Inches(0.75)
    s1.bottom_margin = Inches(1.0)
    s1.left_margin = Inches(0.65)
    s1.right_margin = Inches(0.65)
    
    # Running Header & Footer
    header = s1.header
    ph = header.paragraphs[0]
    ph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    rh = ph.add_run("PPE-CSPNet v2: Real-Time Architecture for Industrial PPE Compliance and Safety Surveillance")
    rh.font.name = FONT_NAME
    rh.font.size = Pt(8)
    rh.font.color.rgb = RGBColor(120, 120, 120)

    footer = s1.footer
    pf = footer.paragraphs[0]
    pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rf = pf.add_run("Authorized academic research preprint. Lovely Professional University. © 2026.")
    rf.font.name = FONT_NAME
    rf.font.size = Pt(7.5)
    rf.font.color.rgb = RGBColor(120, 120, 120)

    # ==========================================
    # 1. PAPER TITLE
    # ==========================================
    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(10)
    p_title.paragraph_format.space_after = Pt(6)
    r_t = p_title.add_run("PPE-CSPNet v2: A Real-Time Architecture for Industrial Personal Protective Equipment Compliance and Safety Surveillance")
    r_t.font.name = FONT_NAME
    r_t.font.size = Pt(22)
    r_t.bold = True

    # Authors
    p_auth = doc.add_paragraph()
    p_auth.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_auth.paragraph_format.space_before = Pt(0)
    p_auth.paragraph_format.space_after = Pt(2)
    r_a = p_auth.add_run("Anushree Sharma, Pooja, and Bibhuti Bhusan Samal")
    r_a.font.name = FONT_NAME
    r_a.font.size = Pt(11)

    p_inst = doc.add_paragraph()
    p_inst.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_inst.paragraph_format.space_before = Pt(0)
    p_inst.paragraph_format.space_after = Pt(12)
    r_i = p_inst.add_run("Lovely Professional University")
    r_i.font.name = FONT_NAME
    r_i.font.size = Pt(10)
    r_i.italic = True

    # Abstract & Keywords
    p_abs = doc.add_paragraph()
    p_abs.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_abs.paragraph_format.space_before = Pt(4)
    p_abs.paragraph_format.space_after = Pt(2)
    p_abs.paragraph_format.line_spacing = 1.0
    p_abs.paragraph_format.left_indent = Inches(0.18)
    p_abs.paragraph_format.right_indent = Inches(0.18)
    
    r_absh = p_abs.add_run("Abstract\u2014")
    r_absh.font.name = FONT_NAME
    r_absh.font.size = Pt(9)
    r_absh.bold = True
    r_absh.italic = True
    
    r_abst = p_abs.add_run(
        "Prompt identification of absent or improperly donned safety gear in industrial working environments necessitates unbroken surveillance "
        "of Personal Protective Equipment (PPE). Addressing this imperative, this document delineates PPE-CSPNet v2, an architectural framework "
        "engineered for instantaneous industrial safety surveillance and compliance monitoring. The structural blueprint couples a compact "
        "3.2-million-parameter Cross-Stage Partial Network (CSPNet) detection backbone with bidirectional Path Aggregation Feature Pyramid Network "
        "(PAN-FPN) feature merging, independent heads for spatial bounding-box regression and semantic categorization, and a secondary photometric "
        "vest verification module operating in accordance with EN ISO 20471 visual criteria. Through cranial and thoracic anatomical sub-zoning, "
        "a multi-person spatial disentanglement subsystem establishes equipment ownership for individual workers. Concurrently, video intake, "
        "model forward passes, and telemetry rendering operate across three decoupled threads to minimize pipeline bottlenecks. Operating on standard "
        "640 x 640 pixel frames, the detection head predicts across six target classes using a composite objective comprising Complete Intersection over "
        "Union (CIoU), binary cross-entropy (BCE), and Distribution Focal Loss (DFL). To rule out civilian attire false alarms, the optical stage enforces "
        "Hue-Saturation-Value (HSV) chromaticity thresholds alongside horizontal morphological filtering for retro-reflective striping. Profiling on "
        "edge-oriented hardware platforms demonstrates throughputs of 124 frames per second (FPS) on an NVIDIA GeForce RTX 3060, 72 FPS on an Apple M2 Pro, "
        "and 58 FPS on an NVIDIA Jetson Orin Nano (8GB), as reported in the architectural baseline. This paper systematically formalizes the system's "
        "structural topology, computational stages, validation logic, spatial association mechanisms, concurrent streaming model, and edge deployment factors."
    )
    r_abst.font.name = FONT_NAME
    r_abst.font.size = Pt(9)

    p_kw = doc.add_paragraph()
    p_kw.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_kw.paragraph_format.space_before = Pt(0)
    p_kw.paragraph_format.space_after = Pt(12)
    p_kw.paragraph_format.line_spacing = 1.0
    p_kw.paragraph_format.left_indent = Inches(0.18)
    p_kw.paragraph_format.right_indent = Inches(0.18)
    
    r_kwh = p_kw.add_run("Index Terms\u2014")
    r_kwh.font.name = FONT_NAME
    r_kwh.font.size = Pt(9)
    r_kwh.bold = True
    r_kwh.italic = True
    
    r_kwt = p_kw.add_run("Personal protective equipment, industrial safety, object detection, CSPNet, PAN-FPN, CIoU loss, optical verification, edge inference, video surveillance.")
    r_kwt.font.name = FONT_NAME
    r_kwt.font.size = Pt(9)

    # ==========================================
    # TWO-COLUMN BODY
    # ==========================================
    s2 = doc.add_section()
    s2.page_width = Inches(8.27)
    s2.page_height = Inches(11.69)
    s2.top_margin = Inches(0.75)
    s2.bottom_margin = Inches(1.0)
    s2.left_margin = Inches(0.65)
    s2.right_margin = Inches(0.65)
    make_two_column_section(s2)

    # I. INTRODUCTION
    add_level1_heading(doc, "I. Introduction")
    add_body(doc, 
        "The mitigation of occupational hazards in industrial workspaces depends substantially on personnel adhering strictly to mandatory safety "
        "gear requirements, foremost among which are protective helmets and high-visibility jackets. When human observers are tasked with auditing "
        "simultaneous video streams, sustained vigil becomes impractical—particularly when multiple laborers converge within shared operational zones "
        "or traverse camera fields of view concurrently. Computer vision pipelines overcome these observational limitations by autonomously localizing "
        "potential protective articles, validating specific photometric and structural signatures, attributing identified items to corresponding workers, "
        "and generating immutable compliance ledgers.", first_indent=False)
    
    add_body(doc, 
        "PPE-CSPNet v2 constitutes an end-to-end blueprint formulated specifically for continuous, real-time safety auditing in industrial facilities. "
        "Its structural synthesis balances four core constraints: minimal deep-learning computational overhead, multi-scale spatial detection capabilities, "
        "auxiliary optical confirmation for high-visibility garments, and distinct compliance tracking per worker. Within this framework, a 3.2M-parameter "
        "CSPNet feature extractor, bidirectional PAN-FPN path routing, decoupled CIoU localization heads, and an EN ISO 20471 optical verification filter "
        "serve as primary computational pillars. The design further incorporates an asynchronous execution strategy to eliminate latency handoffs between "
        "frame ingest, tensor inference, and interface presentation.")
    
    add_body(doc, 
        "A primary technical consideration arises from the inadequacy of chromatic cues alone when confirming safety vests; civilian attire regularly features "
        "fluorescent lime, yellow, or orange pigments. To overcome this ambiguity, PPE-CSPNet v2 adopts a sequential validation paradigm: candidate bounding boxes "
        "generated by the neural network are systematically routed to an image processing filter that screens the torso bounding area for designated HSV "
        "boundaries and retro-reflective striping geometry, dampening spurious false alerts triggered by regular clothing.")
    
    add_body(doc, 
        "Equally crucial is unambiguous individual attribution. In densely populated work zones, simple aggregate tallies of helmets or vests throughout "
        "the visual frame fail to verify individual protection. The spatial engine overcomes spatial ambiguity by partitioning each person's bounding box "
        "into cranial and thoracic coordinate zones, utilizing normalized centroid containment to associate detected equipment with a specific worker. "
        "Through this mechanism, adjacent personnel are audited independently, precluding cross-suppression between distinct compliance assessments.")
    
    add_body(doc, 
        "The subsequent sections of this report outline the overall system arrangement, neural backbone structure, mathematical optimization objectives, "
        "optical vest analysis, spatial worker mapping, concurrent multi-threaded execution, and edge hardware execution benchmarks. Note that all numerical "
        "performance metrics cited represent the parameters documented in the system specification rather than newly derived experimental measurements.")

    # II. SYSTEM REQUIREMENTS AND HIGH-LEVEL TOPOLOGY
    add_level1_heading(doc, "II. System Requirements and High-Level Topology")
    add_body(doc, 
        "Designed to ingest continuous RTSP/H.264 network video feeds, the architecture establishes a 24/7 autonomous monitoring console. The targeted "
        "deployment specifications demand 60+ FPS edge execution, cross-viewpoint industrial CCTV resilience, and multi-worker spatial auditing. "
        "Meeting these criteria dictates a structured modular division separating frame capture, neural tensor evaluation, optical filtering, individual "
        "attribution, and data logging into discrete functional blocks.", first_indent=False)
    
    add_level2_heading(doc, "A. Processing Stages")
    add_body(doc, 
        "The processing pipeline encompasses six sequential functional stages. First, the network video ingestion layer captures incoming RTSP camera streams. "
        "Second, an AsyncPPEInferenceWorker thread buffers incoming frames into a thread-safe circular ring buffer. Third, the PPE-CSPNet v2 backbone processes "
        "the queued frame to generate candidate bounding boxes. Fourth, the EN ISO 20471 verification stage screens proposed vests against precise chromaticity "
        "and reflective tape morphology criteria. Fifth, the multi-person spatial disentanglement engine maps confirmed equipment to respective worker bounding "
        "boxes. Finally, the telemetry dashboard and audit logger display compliance overlays and record structured audit ledgers.")
    
    add_body(doc, 
        "While organized in a logical sequence, execution across these stages remains non-blocking and decoupled. The intake thread captures successive frames "
        "unimpeded, allowing the inference process to pull only the latest available image. Similarly, interface rendering runs asynchronously relative to "
        "video decoding. A ring buffer depth of two frames prevents backlog accumulation, prioritizing immediate temporal fidelity over outdated frame queues.")

    add_level2_heading(doc, "B. Design Objectives")
    add_body(doc, 
        "The lightweight neural backbone ensures feasibility across resource-constrained edge accelerators. Multi-scale feature representations accommodate the "
        "severe scale variations introduced by camera mounting distances and perspective angles. By appending an optical verification stage, the system integrates "
        "a domain-tailored filter specifically for high-visibility apparel. Concurrently, spatial disentanglement resolves equipment attribution ambiguities across "
        "overlapping workers, and asynchronous task scheduling ensures consistent GUI and video responsiveness during model execution.")

    # III. DEEP NEURAL BACKBONE AND DETECTION HEAD
    add_level1_heading(doc, "III. Deep Neural Backbone and Detection Head")
    add_body(doc, 
        "The underlying model architecture uses a 3.2-million-parameter CSPNet backbone operating on letterboxed input tensors resized to 640 x 640 pixels. "
        "Through a structured feature pyramid, the network progressively decreases spatial resolution while expanding channel depth, producing rich representations "
        "across multiple receptive fields to localize both diminutive and expansive visual targets.", first_indent=False)

    add_level2_heading(doc, "A. Feature Hierarchy")
    add_body(doc, 
        "Initial feature reduction occurs within a 3 x 3 strided convolution stem, halving spatial dimensions from 640 x 640 to 320 x 320. Stage 1 produces a "
        "160 x 160 feature map spanning 64 channels to capture fine structural edges. Stage 2 (designated as P3) produces an 80 x 80 grid across 128 channels, "
        "tailored specifically to isolate compact items including hard hats, gloves, and distant heads. Stage 3 (P4) generates a 40 x 40 map with 256 channels, "
        "optimized for medium-scale targets such as safety vests. Stage 4 (P5) yields a 20 x 20 representation encompassing 512 channels, encoding broad context "
        "to localize full-body human figures.")

    # Table I
    add_table_header(doc, "I", "Specified Backbone Feature Stages")
    tbl_feat = doc.add_table(rows=6, cols=5)
    tbl_feat.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_ieee_borders(tbl_feat)
    
    f_headers = ["Stage", "Stride", "Resolution", "Channels", "Example Role"]
    for j, h in enumerate(f_headers):
        c = tbl_feat.rows[0].cells[j]
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = FONT_NAME
        r.font.size = Pt(8)
        r.bold = True
        
    f_rows = [
        ("Stem", "–", "320 × 320", "–", "Initial reduction"),
        ("Stage 1", "4", "160 × 160", "64", "Low-level features"),
        ("P3", "8", "80 × 80", "128", "Small PPE objects"),
        ("P4", "16", "40 × 40", "256", "Safety vests"),
        ("P5", "32", "20 × 20", "512", "Person bodies")
    ]
    for i, rdata in enumerate(f_rows):
        row = tbl_feat.rows[i+1]
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            set_cell_margins(cell, 30, 30, 35, 35)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j in [0, 4] else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = FONT_NAME
            r.font.size = Pt(7.5)
            if j == 0:
                r.bold = True

    add_body(doc, 
        "These hierarchical levels provide complementary visual information: high-resolution stages preserve localized pixel details for small equipment, "
        "while deep stages provide expanded receptive fields for overall scene comprehension. To synthesize both pathways, bidirectional PAN-FPN feature routing "
        "passes contextual information downward and fine spatial boundaries upward, supplying the detection layers with a unified semantic and structural representation.")

    add_level2_heading(doc, "B. Decoupled Detection Heads")
    add_body(doc, 
        "Bounding box prediction and class assignment are segregated into independent branches, each powered by separate 3 x 3 convolutional layers. The "
        "categorization branch outputs class logits across six categories, while the regression branch determines the spatial boundaries of candidate objects. "
        "Decoupling these tasks prevents localization and classification objectives from conflicting within a shared weight matrix, optimizing each branch for "
        "its specific task. All proposed detections are subsequently forwarded to the downstream optical validation and spatial mapping stages.")

    # IV. DETECTION OBJECTIVE AND BOUNDING-BOX OPTIMIZATION
    add_level1_heading(doc, "IV. Detection Objective and Bounding-Box Optimization")
    add_body(doc, 
        "Network training is guided by a weighted multi-task loss integrating CIoU loss, binary cross-entropy, and Distribution Focal Loss:", first_indent=False)
    
    add_equation(doc, "L_total = 7.5·L_CIoU + 0.5·L_BCE + 1.5·L_DFL", 1)
    
    add_body(doc, 
        "The fixed scalar multipliers dictate the relative contribution of each penalty term. Spatial bounding-box alignment receives the highest prioritization "
        "via L_CIoU, while L_BCE and L_DFL optimize class confidence and coordinate distribution modeling, respectively.")

    add_level2_heading(doc, "A. Complete Intersection over Union Loss")
    add_body(doc, 
        "Spatial coordinate regression employs Complete IoU loss, formulated as:")
    
    add_equation(doc, "L_CIoU = 1 - IoU + ( ρ²(b, b_gt) / c² ) + α·v", 2)
    
    add_body(doc, 
        "In this equation, b and b_gt denote predicted and ground-truth bounding box coordinates, ρ(b, b_gt) represents the Euclidean distance separating their "
        "central coordinates, and c denotes the diagonal dimension of the smallest enclosing rectangular box. While the initial term evaluates volumetric "
        "intersection, the second penalizes displacement between bounding centers, and the concluding term enforces aspect ratio consistency:")
    
    add_equation(doc, "v = (4 / π²) · ( arctan(w_gt / h_gt) - arctan(w / h) )²", 3)
    
    add_body(doc, 
        "Here, predicted dimensions are indicated by w and h, corresponding reference labels by w_gt and h_gt, and α serves as an adaptive scaling weight balancing "
        "non-overlapping boundaries.")

    add_level2_heading(doc, "B. Role of the Combined Objective")
    add_body(doc, 
        "The joint loss in (1) supervises the network toward simultaneous geometric precision and semantic accuracy. While CIoU penalizes shape and position errors, "
        "BCE reinforces class discrimination, and DFL refines boundary representations. Working in tandem with decoupled heads, this multi-task objective ensures "
        "that the regression branch outputs precise spatial coordinates while the classification branch supplies calibrated category confidences for downstream "
        "optical verification.")

    # V. DUAL-STAGE OPTICAL SAFETY-VEST VERIFICATION
    add_level1_heading(doc, "V. Dual-Stage Optical Safety-Vest Verification")
    add_body(doc, 
        "To counteract false alarms triggered by ordinary colored shirts, PPE-CSPNet v2 introduces a two-tier screening process combining neural bounding proposals "
        "with rule-based photometric checks.", first_indent=False)

    add_level2_heading(doc, "A. Stage 1: Neural Proposal")
    add_body(doc, 
        "The primary network extracts candidate safety vest bounding boxes. A detection is forwarded to the optical screening stage only when its classification "
        "confidence satisfies the proposal threshold:")
    
    add_equation(doc, "P(vest) ≥ 0.40", 4)
    
    add_body(doc, 
        "Rather than certifying compliance outright, this gating threshold serves as an initial spatial filter, isolating image patches for subsequent photometric "
        "and morphological evaluation.")

    add_level2_heading(doc, "B. Stage 2A: HSV Chromaticity Bounds")
    add_body(doc, 
        "The candidate thorax region is transformed into Hue-Saturation-Value (HSV) color space and evaluated against precise limits:")
    
    add_equation(doc, "25° ≤ H ≤ 45°", 5)
    add_equation(doc, "S ≥ 120", 6)
    add_equation(doc, "V ≥ 140", 7)
    
    add_body(doc, 
        "While Hue isolates fluorescent yellow-green hues, Saturation and Value enforce minimum chromatic richness and luminance, focusing the check on the expected "
        "chest area of the worker.")

    add_level2_heading(doc, "C. Stage 2B: Retro-Reflective Tape Morphology")
    add_body(doc, 
        "To detect reflective bands, the verifier applies Otsu adaptive thresholding followed by horizontal morphological opening using a customized rectangular structuring element:")
    
    add_equation(doc, "K = [1 × 15]", 8)
    
    add_body(doc, 
        "This kernel geometry highlights elongated horizontal striping while suppressing unaligned, isolated specular noise. Bounding box proposals that exhibit both "
        "fluorescent chromaticity and retro-reflective striping are certified, preventing ordinary yellow or orange civilian shirts from registering as compliant safety vests.")

    # VI. MULTI-PERSON SPATIAL DISENTANGLEMENT
    add_level1_heading(doc, "VI. Multi-Person Spatial Disentanglement")
    add_body(doc, 
        "In crowded industrial settings, the mere detection of a hard hat or vest in a frame does not ensure that all personnel are protected. Equipment must be accurately "
        "linked to the worker wearing it. PPE-CSPNet v2 achieves this through an anatomical sub-zoning method applied to each detected worker bounding box (x1, y1, x2, y2) "
        "of width w = x2 - x1 and height h = y2 - y1.", first_indent=False)
    
    add_body(doc, 
        "The cranial sub-zone is constrained to the top 20% of the person's bounding box:")
    
    add_equation(doc, "B_cran = [x1, y1, x2, y1 + 0.20·h]", 9)
    
    add_body(doc, 
        "Restricting headgear association to this upper section prevents lower-body items from erroneously satisfying the hard hat check. The thoracic sub-zone encompasses "
        "the middle 45% of the worker's bounding height:")
    
    add_equation(doc, "B_thor = [x1, y1 + 0.20·h, x2, y1 + 0.65·h]", 10)
    
    add_body(doc, 
        "This mid-body partition defines the region for safety vest association and supplies the image crop examined by the optical verifier.")

    add_level2_heading(doc, "A. Normalized Centroid Containment")
    add_body(doc, 
        "Equipment-to-worker attribution relies on evaluating the normalized centroid coordinates of detected gear relative to the worker's bounding area. Normalizing these "
        "coordinates relative to the person's dimensions ensures consistent matching across varying camera distances, subject heights, and perspective foreshortening.")

    add_level2_heading(doc, "B. Independent Worker Auditing")
    add_body(doc, 
        "Adjacent workers are audited independently, strictly prohibiting cross-person Non-Maximum Suppression (NMS). Suppressing overlapping detections across nearby "
        "individuals would risk dropping valid equipment detections simply because workers stand close together. By evaluating cranial and thoracic zones per worker "
        "independently, the spatial engine ensures that compliant and non-compliant workers standing side-by-side are audited without cross-suppression.")

    # VII. ASYNCHRONOUS MULTI-THREADED VIDEO PROCESSING
    add_level1_heading(doc, "VII. Asynchronous Multi-Threaded Video Processing")
    add_body(doc, 
        "To maintain pipeline responsiveness and eliminate video lag, PPE-CSPNet v2 employs an AsyncPPEInferenceWorker architecture that decouples video ingest, model "
        "forward evaluation, and interface rendering across three dedicated threads.", first_indent=False)

    add_level2_heading(doc, "A. Thread 1: Capture Worker")
    add_body(doc, 
        "The ingestion thread decodes RTSP/H.264 streams and deposits incoming frames into a thread-safe circular buffer limited to a depth of two frames. Restricting queue size "
        "ensures that inference operations always pull the freshest available frame, preventing historical frame lag in live surveillance feeds.")

    add_level2_heading(doc, "B. Thread 2: Inference Worker")
    add_body(doc, 
        "The inference worker pulls the latest frame from the buffer, runs FP16 tensor inference, applies the optical vest filter, and maps detected items to individual workers. "
        "Operating independently of capture, this design allows network video ingestion to proceed uninterrupted while the model processes the selected frame.")

    add_level2_heading(doc, "C. Thread 3: Renderer and Dashboard")
    add_body(doc, 
        "The presentation thread updates visual bounding overlays, flags non-compliant personnel, logs structured audit records, and refreshes the user interface at 60+ FPS. "
        "Decoupling visualization from model execution guarantees smooth, responsive console interaction regardless of momentary inference variations.")

    add_level2_heading(doc, "D. Pipeline Behavior")
    add_body(doc, 
        "The tri-threaded system divides labor into capture, compute, and present stages, with the dual-frame ring buffer mediating handoffs between ingest and inference. This "
        "non-blocking design maintains smooth display refresh rates while keeping pipeline latency within practical operational limits.")

    # VIII. HARDWARE BENCHMARKS AND DEPLOYMENT CONSIDERATIONS
    add_level1_heading(doc, "VIII. Hardware Benchmarks and Deployment Considerations")
    add_body(doc, 
        "The architecture document reports benchmark metrics across three standard hardware platforms, representing a centralized workstation, an operator terminal, and an "
        "on-site edge unit:", first_indent=False)

    # Table II
    add_table_header(doc, "II", "Hardware Benchmarks Reported in Architecture Specification")
    tbl_hw = doc.add_table(rows=4, cols=5)
    tbl_hw.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_ieee_borders(tbl_hw)
    
    hw_headers = ["Platform Hardware", "Inference Precision", "Latency", "Frame Rate", "Operational Target"]
    for j, h in enumerate(hw_headers):
        c = tbl_hw.rows[0].cells[j]
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.font.name = FONT_NAME
        r.font.size = Pt(8)
        r.bold = True
        
    hw_rows = [
        ("NVIDIA GeForce RTX 3060", "FP16 (TensorRT)", "8.1 ms", "124 FPS", "Multi-stream central workstation"),
        ("Apple M2 Pro (Metal MPS)", "FP32 (PyTorch)", "13.8 ms", "72 FPS", "Real-time monitoring terminal"),
        ("NVIDIA Jetson Orin Nano (8GB)", "FP16 (TensorRT)", "17.2 ms", "58 FPS", "On-site edge industrial appliance")
    ]
    for i, rdata in enumerate(hw_rows):
        row = tbl_hw.rows[i+1]
        for j, val in enumerate(rdata):
            cell = row.cells[j]
            set_cell_margins(cell, 25, 25, 30, 30)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT if j in [0, 4] else WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(val)
            r.font.name = FONT_NAME
            r.font.size = Pt(7.5)
            if j == 0:
                r.bold = True

    add_level2_heading(doc, "A. Interpreting the Reported Values")
    add_body(doc, 
        "The RTX 3060 (124 FPS) and Apple M2 Pro (72 FPS) platforms comfortably surpass the 60 FPS target, while the Jetson Orin Nano operates at 58 FPS. These figures should "
        "be viewed as reported benchmark references; practical on-site throughput must account for video decoding, buffer transfers, optical verification, and GUI rendering overhead.")

    add_level2_heading(doc, "B. Deployment Roles")
    add_body(doc, 
        "While the high-throughput RTX 3060 serves centralized multi-camera processing, edge devices like the Jetson Orin Nano allow localized processing near the camera source, "
        "eliminating raw video bandwidth bottlenecks to remote servers.")

    # IX. DISCUSSION
    add_level1_heading(doc, "IX. Discussion")
    add_body(doc, 
        "PPE-CSPNet v2 balances learned neural representations with rule-based photometric filtering and geometric spatial mapping. Multi-scale feature pyramids ensure robust "
        "localization of varying object sizes across CCTV viewpoints, decoupled heads isolate classification from bounding box regression, and optical verification eliminates "
        "false alarms from civilian garments. Concurrently, anatomical sub-zoning resolves individual equipment attribution in crowded scenes, and asynchronous threading maintains "
        "responsive operational frame rates.", first_indent=False)
    
    add_body(doc, 
        "Practical deployments must account for real-world environmental factors: shifting daylight, deep crane shadows, and camera white balance can influence color-space verification. "
        "In addition, small protective items (e.g., gloves) may become difficult to resolve at long surveillance distances. Thorough on-site validation across target camera angles, "
        "lighting conditions, and multi-stream workloads is therefore essential.")

    # X. OPERATIONAL WORKFLOW AND DATA FLOW
    add_level1_heading(doc, "X. Operational Workflow and Data Flow")
    add_body(doc, 
        "Frame processing progresses through the following sequential pipeline: (1) incoming RTSP video is ingested and buffered by the capture thread; (2) the inference thread pulls "
        "the newest frame, normalizes it, and resizes it to 640 x 640 pixels; (3) the CSPNet backbone and PAN-FPN neck generate multi-scale feature representations; (4) decoupled detection "
        "heads output bounding boxes and class probabilities; (5) vest candidates meeting P(vest) ≥ 0.40 undergo HSV chromaticity and retro-reflective stripe verification; (6) confirmed "
        "equipment items are bound to worker bounding boxes via cranial and thoracic spatial mapping; and (7) the presentation thread draws compliance overlays on the console and records "
        "audit events to disk.", first_indent=False)

    # XI. IMPLEMENTATION NOTES AND CONFIGURATION
    add_level1_heading(doc, "XI. Implementation Notes and Configuration")
    add_body(doc, 
        "Key numerical parameters governing system behavior are consolidated in Table III:", first_indent=False)

    # Table III
    add_table_header(doc, "III", "Principal Configuration Values in Specification")
    tbl_cfg = doc.add_table(rows=12, cols=2)
    tbl_cfg.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_ieee_borders(tbl_cfg)
    
    cfg_data = [
        ("Parameter", "Specified Value"),
        ("Network input", "640 × 640 pixels"),
        ("Backbone size", "3.2M parameters"),
        ("Detection classes", "6"),
        ("Vest proposal confidence", "≥ 0.40"),
        ("Hue range", "25°–45°"),
        ("Minimum saturation", "120"),
        ("Minimum value", "140"),
        ("Morphology kernel", "1 × 15"),
        ("Cranial zone", "Upper 20% of worker box"),
        ("Thoracic zone", "20%–65% of worker-box height"),
        ("Ring-buffer capacity", "2 frames")
    ]
    for idx, (p_name, p_val) in enumerate(cfg_data):
        r = tbl_cfg.rows[idx]
        c0, c1 = r.cells[0], r.cells[1]
        c0.width, c1.width = Inches(1.8), Inches(1.5)
        set_cell_margins(c0, 20, 20, 30, 30)
        set_cell_margins(c1, 20, 20, 30, 30)
        p0, p1 = c0.paragraphs[0], c1.paragraphs[0]
        p0.paragraph_format.space_after = Pt(0)
        p1.paragraph_format.space_after = Pt(0)
        r0 = p0.add_run(p_name)
        r0.font.name = FONT_NAME
        r0.font.size = Pt(7.5)
        if idx == 0:
            r0.bold = True
            p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
        else:
            p0.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        r1 = p1.add_run(p_val)
        r1.font.name = FONT_NAME
        r1.font.size = Pt(7.5)
        if idx == 0:
            r1.bold = True

    add_body(doc, 
        "System testing should assess detection accuracy, optical vest verification, and spatial equipment attribution as distinct evaluation dimensions to ensure reliable "
        "performance across changing operational conditions.")

    # XII. LIMITATIONS AND REPRODUCIBILITY
    add_level1_heading(doc, "XII. Limitations and Reproducibility")
    add_body(doc, 
        "The architecture specification clearly outlines core processing components and key parameter thresholds. Complete experimental replication, however, requires documenting "
        "supplementary training details, such as dataset distributions, optimization schedules, and augmentations.", first_indent=False)
    
    add_body(doc, 
        "In addition, establishing formal human review workflows is recommended for borderline cases where heavy occlusion, severe lens glare, or extreme camera distances "
        "introduce uncertainty. Verifying sustained throughput under actual field thermal conditions and continuous video workloads is equally important for edge hardware deployments.")

    # XIII. CONCLUSION AND FUTURE WORK
    add_level1_heading(doc, "XIII. Conclusion and Future Work")
    add_body(doc, 
        "PPE-CSPNet v2 provides an efficient framework for real-time industrial PPE surveillance. By combining a 3.2M-parameter CSPNet backbone, bidirectional PAN-FPN feature routing, "
        "decoupled detection heads, EN ISO 20471 optical vest verification, and anatomical worker attribution, the architecture addresses key failure modes of standard detectors in "
        "surveillance environments. An asynchronous tri-threaded pipeline ensures responsive processing on edge hardware. Future research directions include cross-camera worker "
        "re-identification, thermal multimodal fusion for low-light conditions, and IoT smart helmet telemetry integration.", first_indent=False)

    # Save to both target locations
    doc.save(OUTPUT_DOCX_ROOT)
    doc.save(OUTPUT_DOCX_DOCS)
    print(f"Rewritten Word document created at:\n  - {OUTPUT_DOCX_ROOT}")

if __name__ == "__main__":
    build_word_doc()
