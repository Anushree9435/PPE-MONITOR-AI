"""
Builds a beautifully styled Word Document (.docx) for the
3-Person Classroom Demonstration Script.
"""
import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

DOCS_DIR = r".\docs"
ROOT_DIR = r"."

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def create_word_doc():
    doc = docx.Document()
    
    # Page Setup (Standard Letter / A4 with 0.8 in margins)
    for section in doc.sections:
        section.top_margin = Inches(0.8)
        section.bottom_margin = Inches(0.8)
        section.left_margin = Inches(0.8)
        section.right_margin = Inches(0.8)

    # Styles & Fonts
    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = 'Segoe UI'
    font_normal.size = Pt(11)
    font_normal.color.rgb = RGBColor(30, 41, 59) # #1E293B

    # Document Header Title Box
    title_p = doc.add_paragraph()
    title_p.paragraph_format.space_before = Pt(0)
    title_p.paragraph_format.space_after = Pt(4)
    run_title = title_p.add_run("CLASSROOM DEMONSTRATION SCRIPT")
    run_title.font.name = 'Segoe UI'
    run_title.font.size = Pt(22)
    run_title.font.bold = True
    run_title.font.color.rgb = RGBColor(14, 116, 144) # Deep Cyan #0E7490

    sub_p = doc.add_paragraph()
    sub_p.paragraph_format.space_after = Pt(14)
    run_sub = sub_p.add_run("PPE Safety Compliance Detector Across Camera Viewpoints (3-Person Team)")
    run_sub.font.name = 'Segoe UI'
    run_sub.font.size = Pt(13)
    run_sub.font.color.rgb = RGBColor(71, 85, 105) # Slate

    # Metadata Callout Box
    table_meta = doc.add_table(rows=1, cols=1)
    table_meta.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_meta.autofit = False
    table_meta.columns[0].width = Inches(6.8)
    cell_meta = table_meta.cell(0, 0)
    set_cell_background(cell_meta, "F0FDF4") # Light emerald tint
    set_cell_margins(cell_meta, top=140, bottom=140, left=180, right=180)

    p_m = cell_meta.paragraphs[0]
    p_m.paragraph_format.space_after = Pt(0)
    r = p_m.add_run("🎓 Classroom Setting: ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 128, 61)
    p_m.add_run("Laptop connected to Classroom Projector via HDMI\n")
    
    r = p_m.add_run("⏱️ Target Duration: ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 128, 61)
    p_m.add_run("6 to 8 Minutes total (Person 1: 2m | Person 2: 2m | Person 3: 3.5m)\n")

    r = p_m.add_run("💻 Tabs to Open Before Starting: ")
    r.font.bold = True
    r.font.color.rgb = RGBColor(21, 128, 61)
    p_m.add_run("Tab 1: presentation_slides.html (or PPT) | Tab 2: http://localhost:8501")

    doc.add_paragraph().paragraph_format.space_after = Pt(10)

    # Function to add Speaker Header
    def add_speaker_section(name_role, time_slides, color_hex):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(16)
        h.paragraph_format.space_after = Pt(6)
        r_box = h.add_run("❚ " + name_role.upper())
        r_box.font.name = 'Segoe UI'
        r_box.font.size = Pt(14)
        r_box.font.bold = True
        r_box.font.color.rgb = RGBColor.from_string(color_hex)

        sub = doc.add_paragraph()
        sub.paragraph_format.space_after = Pt(8)
        r_sub = sub.add_run(f"Duration: {time_slides}")
        r_sub.font.size = Pt(10)
        r_sub.font.bold = True
        r_sub.font.color.rgb = RGBColor(100, 116, 139)

    def add_cue(cue_text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(4)
        p.paragraph_format.space_after = Pt(4)
        r = p.add_run("👉 Stage Action: " + cue_text)
        r.font.name = 'Segoe UI'
        r.font.size = Pt(9.5)
        r.font.italic = True
        r.font.bold = True
        r.font.color.rgb = RGBColor(180, 83, 9) # Amber

    def add_dialogue(slide_title, speech):
        h_slide = doc.add_paragraph()
        h_slide.paragraph_format.space_before = Pt(8)
        h_slide.paragraph_format.space_after = Pt(2)
        r_st = h_slide.add_run(slide_title)
        r_st.font.size = Pt(11.5)
        r_st.font.bold = True
        r_st.font.color.rgb = RGBColor(15, 23, 42)

        # Dialogue box
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        tbl.columns[0].width = Inches(6.8)
        c = tbl.cell(0, 0)
        set_cell_background(c, "F8FAFC") # Soft light grey
        set_cell_margins(c, top=100, bottom=100, left=140, right=140)
        p_d = c.paragraphs[0]
        p_d.paragraph_format.space_after = Pt(0)
        p_d.paragraph_format.line_spacing = 1.2
        r_sp = p_d.add_run(speech)
        r_sp.font.size = Pt(10.5)
        r_sp.font.color.rgb = RGBColor(30, 41, 59)

        doc.add_paragraph().paragraph_format.space_after = Pt(4)

    # =========================================================================
    # PERSON 1
    # =========================================================================
    add_speaker_section("PERSON 1: Opening & The Real-World Problem", "Time: ~2 Minutes | Slides 1, 2, 3", "0284C7")
    add_cue("Stand on the left side facing the teacher and classmates. Smile and speak with confidence.")
    
    add_dialogue("SLIDE 1: Title Screen on Projector",
        '"Good morning, respected teacher, and good morning classmates.\n\n'
        'Today, our group is demonstrating our project: PPE Safety Compliance Detector Across Camera Viewpoints.\n\n'
        'Our team has 3 members:\n'
        '• Myself, [Person 1 Name] — I will introduce the project and the real-world problem we are solving.\n'
        '• My teammate, [Person 2 Name] — who will explain how our AI detects safety gear and checks worker compliance.\n'
        '• And [Person 3 Name] — who will operate the laptop and show you our live working demo right here using our webcam on the projector.\n\n'
        'Let\'s look at why this project is important."'
    )

    add_cue("Person 3 presses Spacebar to switch to Slide 2.")
    add_dialogue("SLIDE 2: The Real-World Problem",
        '"On construction sites and in factories, thousands of injuries happen every year because workers forget to wear their safety gear.\n\n'
        'There are 3 main items required by law:\n'
        '1. A Safety Helmet — to protect against falling objects and head trauma.\n'
        '2. A Reflective Vest — so vehicles, cranes, and coworkers can clearly spot the worker.\n'
        '3. And Safety Gloves — to protect hands from cuts, chemicals, and burns.\n\n'
        'A human supervisor cannot watch dozens of workers all day long. That\'s why factories use CCTV cameras with AI to automatically detect who is wearing safety gear and who is not.\n\n'
        'Here is the big challenge we tackled:\n'
        'Most AI models on the internet are trained on photos taken from the front at eye level.\n'
        'But in real factories, security cameras are mounted high up on ceilings or 10-meter poles looking down.\n\n'
        'From high above, everything changes: the helmet blocks the view of the safety vest, and a human body looks round like a circle instead of tall. As a result, standard AI models fail and send false alarms.\n\n'
        'Our project solves this: we built an automated detection system and measured exactly how much the camera angle affects accuracy."'
    )

    add_cue("Person 3 presses Spacebar to switch to Slide 3.")
    add_dialogue("SLIDE 3: Image Processing Basics",
        '"Before the AI looks at the camera feed, our system does two simple things:\n'
        '1. It takes each video frame and standardizes it to a clean square size (640 x 640) without stretching or distorting the person\'s proportions.\n'
        '2. It processes the image at different zoom levels: close-up for small things like helmets and gloves, and wider for full human bodies.\n\n'
        'Now, my teammate [Person 2 Name] will explain how the AI model actually detects the safety gear."'
    )

    add_cue("Person 1 steps back; Person 2 steps forward to the center.")

    # =========================================================================
    # PERSON 2
    # =========================================================================
    add_speaker_section("PERSON 2: How the AI Works & What We Built", "Time: ~2 Minutes | Slides 4, 5, 6", "0D9488")
    
    add_dialogue("SLIDE 4: Our AI Model (YOLOv8)",
        '"Thank you, [Person 1 Name].\n\n'
        'To detect safety gear, we used a modern AI model called YOLOv8.\n\n'
        'What makes YOLO great for classroom and industrial use is speed. In just a few milliseconds, it scans the entire camera frame at once, locates every person in the room, and draws a bounding box around them.\n\n'
        'At the same time, it classifies what gear they are wearing into 6 simple categories:\n'
        'Helmet, No Helmet, Vest, No Vest, Gloves, and Person."'
    )

    add_cue("Person 3 presses Spacebar to switch to Slide 5.")
    add_dialogue("SLIDE 5: How We Trained & Tested the Model",
        '"Instead of training from complete scratch, we used Transfer Learning. We took a base model that already understands visual shapes, and fine-tuned it specifically on construction safety datasets.\n\n'
        'To test if camera angle really breaks the AI, we divided our testing into 4 camera views:\n'
        '1. Frontal View: Normal eye-level camera (0 to 15 degrees).\n'
        '2. Side View: Angled corner camera (45 to 60 degrees).\n'
        '3. Overhead View: Ceiling camera looking straight down (75 degrees).\n'
        '4. Far Distance: A camera 40 meters away.\n\n'
        'This allowed us to measure the exact drop in accuracy between a normal camera and a ceiling camera."'
    )

    add_cue("Person 3 presses Spacebar to switch to Slide 6.")
    add_dialogue("SLIDE 6: Our Compliance Rule Engine & Bug Fixes",
        '"Once the AI detects a person, our system divides their body into 3 simple zones to audit compliance:\n'
        '• Head Zone (top 30%): If no hardhat is detected, it triggers ALERT: NO HELMET.\n'
        '• Chest Zone (middle body): If reflective vest striping is missing, it triggers ALERT: NO VEST.\n'
        '• Hands Zone (bottom): If bare hands are detected without gloves, it triggers ALERT: NO GLOVES.\n\n'
        'A real bug we solved during testing:\n'
        'When we first tested our webcam, the AI saw a wooden wardrobe door in the background and mistakenly thought it was a tall human wearing a vest!\n\n'
        'We fixed this by adding an architectural boundary filter: if an object touches the ceiling and floor at the edge of the room and never moves, our code recognizes it as stationary furniture and ignores it. That way, only real people are audited.\n\n'
        'Now, my teammate [Person 3 Name] will show you our results and our live working demo right here in the classroom."'
    )

    add_cue("Person 2 steps back; Person 3 steps forward to operate the laptop.")

    # =========================================================================
    # PERSON 3
    # =========================================================================
    add_speaker_section("PERSON 3: Results, Live Classroom Demo & Deployment", "Time: ~3.5 Minutes | Slides 7, 8, LIVE DEMO, 9, 10", "16A34A")

    add_dialogue("SLIDE 7: What We Discovered (The Big Drop)",
        '"Thank you, [Person 2 Name].\n\n'
        'Slide 7 shows our main scientific finding:\n'
        '• On a normal Frontal camera, our model achieves 90% accuracy.\n'
        '• But when the camera moves to a high Overhead ceiling view, accuracy drops to 46%.\n\n'
        'That is a massive 48.8% drop in performance!\n\n'
        'The reason is simple: from high above, the helmet blocks the view of the vest, and a human body looks round instead of tall. This proves that factory safety AI must be specially adapted for high ceiling cameras."'
    )

    add_cue("Person 3 presses Spacebar to switch to Slide 8.")
    add_dialogue("SLIDE 8: Real-Time Speed (60 FPS)",
        '"To make this usable in a real factory, the video cannot lag or freeze.\n\n'
        'Heavy AI models can make video choppy. We solved this by running the AI in a separate background thread while the video stream plays smoothly at 60 frames per second with zero lag.\n\n'
        'Let\'s see it working live right now on the projector."'
    )

    # SPECIAL LIVE DEMO BOX
    add_cue("Person 3 presses Alt + Tab to switch to browser at http://localhost:8501. ALL 3 MEMBERS step in front of the laptop camera together!")
    
    table_demo = doc.add_table(rows=1, cols=1)
    table_demo.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_demo.autofit = False
    table_demo.columns[0].width = Inches(6.8)
    cell_demo = table_demo.cell(0, 0)
    set_cell_background(cell_demo, "FEF3C7") # Warm yellow alert
    set_cell_margins(cell_demo, top=140, bottom=140, left=160, right=160)

    p_d = cell_demo.paragraphs[0]
    p_d.paragraph_format.space_after = Pt(0)
    p_d.paragraph_format.line_spacing = 1.2
    r_dh = p_d.add_run("🔴 LIVE CLASSROOM DEMONSTRATION WALKTHROUGH\n")
    r_dh.font.bold = True
    r_dh.font.size = Pt(11)
    r_dh.font.color.rgb = RGBColor(180, 83, 9)

    p_d.add_run(
        'Person 3 points to the screen and says:\n\n'
        '1. "As you can see on the projector, our dashboard displays two live video feeds:\n'
        '   - On the left is our Frontal CCTV feed coming live from our laptop webcam.\n'
        '   - On the right is our simulated Overhead CCTV feed.\n\n'
        '2. Notice that as all three of us stand here in the classroom, the AI detects all of us at the same time. Each of us gets our own independent detection box.\n\n'
        '3. Because none of us are wearing industrial hardhats or safety vests right now, you can immediately see the localized red warning boxes:\n'
        '   - On our heads: ALERT: NO HELMET\n'
        '   - On our chests: ALERT: NO VEST\n\n'
        '4. (Person 3 raises hands) When I raise my hands toward the camera, the system checks my hand zone. Because I have bare hands, it triggers ALERT: NO GLOVES.\n\n'
        '5. Notice that the classroom blackboard, desks, and doors in the background are completely ignored — only real people are audited.\n\n'
        '6. At the bottom of the screen, our live HUD shows the active count of workers and safety violations updating in real time with zero delay."'
    )

    doc.add_paragraph().paragraph_format.space_after = Pt(6)

    add_cue("Person 3 presses Alt + Tab back to slides, then presses Spacebar for Slide 9.")
    add_dialogue("SLIDE 9: Industrial CCTV Deployment & Automated Safety Alerting",
        '"Slide 9 shows how this software integrates into real factory surveillance:\n\n'
        '1. Multi-Camera Processing: Our system is not limited to a single webcam. It can connect to multiple industrial RTSP network cameras simultaneously across different work zones.\n'
        '2. Instant Incident Logging: Every single violation (NO HELMET, NO VEST, NO GLOVES) automatically logs the worker\'s photo, timestamp, and camera location to a safety audit log.\n'
        '3. Automated Site Alerts: When a severe hazard occurs, the system can trigger immediate acoustic alarms or notify the safety officer\'s screen without human fatigue.\n'
        '4. Edge Hardware Compatibility: It runs smoothly on standard PCs, workstations, or embedded units like NVIDIA Jetson without needing internet or cloud servers."'
    )

    add_cue("Person 3 presses Spacebar to switch to Slide 10.")
    add_dialogue("SLIDE 10: Conclusion & Wrap-Up",
        '"To conclude our presentation:\n'
        '1. We built a fast, real-time safety monitoring system that runs at 60 FPS and detects helmets, vests, and gloves.\n'
        '2. We scientifically proved that high ceiling cameras cause a 48.8% accuracy drop, which industrial cameras must account for.\n'
        '3. And we engineered an automated incident logging and multi-camera surveillance architecture for real-world deployment.\n\n'
        'That concludes our demonstration. Thank you so much, and we are ready for any questions!"'
    )

    add_cue("All 3 team members stand attentively, ready for teacher Q&A.")

    # =========================================================================
    # TEACHER Q&A CHEAT SHEET (TABLE)
    # =========================================================================
    doc.add_page_break()
    h_qa = doc.add_paragraph()
    h_qa.paragraph_format.space_before = Pt(8)
    h_qa.paragraph_format.space_after = Pt(6)
    r_qa = h_qa.add_run("TEACHER Q&A DEFENSE CHEAT SHEET (Simple 1-Line Answers)")
    r_qa.font.name = 'Segoe UI'
    r_qa.font.size = Pt(14)
    r_qa.font.bold = True
    r_qa.font.color.rgb = RGBColor(14, 116, 144)

    qa_rows = [
        ("What AI model are you using?", "Person 2", "We are using YOLOv8, which is a fast single-stage object detector that finds people and PPE classes in real time."),
        ("Why does it drop by 48.8% from the ceiling?", "Person 3", "Because from high above, the helmet blocks the view of the vest, and a human body looks round instead of tall, which confuses the standard model."),
        ("What are the 3 safety items it checks?", "Person 1", "Safety Helmet on the head, Reflective Safety Vest on the torso, and Protective Gloves on the hands."),
        ("How did you fix furniture/cupboards being detected as people?", "Person 2", "We added an architectural boundary filter: static objects that touch the ceiling and floor at the room edge are recognized as furniture and filtered out."),
        ("Why did the live webcam video not lag on the projector?", "Person 3", "We ran the AI inference in a separate background thread so the video capture stays at a smooth 60 frames per second without stuttering."),
        ("Can this connect to real industrial CCTV cameras?", "Person 3", "Yes, our architecture connects to standard RTSP network security cameras and USB cameras, streaming directly into our dashboard.")
    ]

    t_qa = doc.add_table(rows=1, cols=3)
    t_qa.alignment = WD_TABLE_ALIGNMENT.CENTER
    t_qa.autofit = False
    t_qa.columns[0].width = Inches(2.2)
    t_qa.columns[1].width = Inches(1.1)
    t_qa.columns[2].width = Inches(3.5)

    headers = ["Teacher Question", "Who Answers", "Simple Plain-English Answer"]
    hdr_cells = t_qa.rows[0].cells
    for i, title in enumerate(headers):
        hdr_cells[i].text = title
        set_cell_background(hdr_cells[i], "0F172A") # Dark navy
        set_cell_margins(hdr_cells[i], top=100, bottom=100, left=120, right=120)
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for run in p.runs:
            run.font.bold = True
            run.font.size = Pt(9.5)
            run.font.color.rgb = RGBColor(56, 189, 248) # Cyan

    for q, who, ans in qa_rows:
        row_cells = t_qa.add_row().cells
        row_cells[0].text = q
        row_cells[1].text = who
        row_cells[2].text = ans
        for idx in range(3):
            set_cell_margins(row_cells[idx], top=80, bottom=80, left=100, right=100)
            p = row_cells[idx].paragraphs[0]
            if idx == 1:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for run in p.runs:
                run.font.size = Pt(9.5)
                if idx == 0:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(15, 23, 42)
                elif idx == 1:
                    run.font.bold = True
                    run.font.color.rgb = RGBColor(14, 116, 144)
                else:
                    run.font.color.rgb = RGBColor(51, 65, 85)

    # Save to both locations
    path_docs = os.path.join(DOCS_DIR, "Classroom_Demonstration_Script_3_Persons.docx")
    path_root = os.path.join(ROOT_DIR, "Classroom_Demonstration_Script.docx")
    doc.save(path_docs)
    doc.save(path_root)
    print("Word document generated successfully at:")
    print("-", path_docs)
    print("-", path_root)

if __name__ == "__main__":
    create_word_doc()
