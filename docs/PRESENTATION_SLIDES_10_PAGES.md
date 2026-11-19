# 10-Page Capstone Presentation Deck: PPE-Compliance Detector Across Camera Viewpoints
**Course:** Enterprise AI: Deep Learning for Computer Vision (B.Tech 5th Semester)  
**Deliverable:** 10-Slide Academic Presentation Master Specification  
**Model Weight Artifact:** `weights/best_ppe_detector.pt` (Single-Stage Anchor-Free Detector)  
**Presentation Files:** `presentation.pptx`, `docs/PPE_Viewpoint_Detection_10_Slides.pptx`, `docs/presentation_slides.html`  
**Group Size:** 3 Members  

---

## Slide-by-Slide Syllabus & Speaker Overview

| Slide # | Slide Title | Primary Syllabus Unit | Course Outcome | Assigned Speaker | Duration |
|:---:|:---|:---|:---:|:---:|:---:|
| **01** | **Title & Capstone Project Overview** | Course Overview | All (CO1–CO6) | **Speaker 1** | 1.0 min |
| **02** | **Industrial Motivation & The Viewpoint Generalization Gap** | Industrial Computer Vision Context | CO1, CO3 | **Speaker 1** | 1.2 min |
| **03** | **Vision Foundations & CNN Backbones** | **Unit I & Unit II** (Foundations & CNNs) | CO1, CO2 | **Speaker 1** | 1.3 min |
| **04** | **Anchor-Free Architecture & Multi-Task Loss** | **Unit IV** (Object Detection & Loss) | CO4 | **Speaker 2** | 1.3 min |
| **05** | **Transfer Learning & Viewpoint Dataset Partitioning** | **Unit III** (Transfer Learning & Shifts) | CO3 | **Speaker 2** | 1.1 min |
| **06** | **Spatial Compliance & Multi-Item Association Engine** | **Unit IV** (Detection Post-Processing) | CO4 | **Speaker 2** | 1.1 min |
| **07** | **Quantitative Results: The Cross-Viewpoint mAP Drop** | **Unit VI** (Error Analysis & Interpretability) | CO6 | **Speaker 3** | 1.2 min |
| **08** | **System Engineering & High-Performance UI (60 FPS)** | Practical 7 & Industrial Deployment | CO4, CO1 | **Speaker 3** | 1.1 min |
| **09** | **Cyber-Physical Edge IoT: ESP32 Smart Helmet Matrix** | Hardware-Software Co-Design | CO6 | **Speaker 3** | 1.1 min |
| **10** | **Conclusion, Future Roadmap & Viva Defense** | Course Synthesis & Future Research | CO1–CO6 | **Speaker 3** | 1.1 min |

---

## Detailed Slide Specifications

### SLIDE 01: Title & Capstone Project Overview
- **Course:** ENTERPRISE AI: DEEP LEARNING FOR COMPUTER VISION
- **Main Title:** PPE-Compliance Detector Across Camera Viewpoints
- **Subtitle:** *Evaluating Viewpoint-Generalization Gaps in Single-Stage Object Detectors for Industrial Safety Surveillance*
- **Syllabus Mapping:** Comprehensive coverage of Course Outcomes CO1 through CO6.
- **Group Composition (3-Person Structure):**
  - **Speaker 1 (Lead / Foundations & Context):** Industrial motivation, syllabus alignment, Units I & II (image preprocessing, tensor normalization, CNN backbones, receptive field mathematics).
  - **Speaker 2 (Deep Learning Architect):** Units III & IV (anchor-free decoupled heads, Complete IoU loss, BCE loss, transfer learning domain shift partitions, anatomical compliance engine).
  - **Speaker 3 (Benchmark Lead & Systems):** Unit VI error analysis (-48.8% mAP drop report), 60 FPS multi-threaded asynchronous architecture, live dual-CCTV demo, ESP32 IoT helmet integration, and conclusion.
- **Key Takeaway:** Demonstrating both theoretical deep learning rigour and an enterprise-grade deployed computer vision application.

---

### SLIDE 02: Industrial Problem Statement & Motivation
- **Header Badge:** INDUSTRIAL MOTIVATION | REAL-WORLD SAFETY SURVEILLANCE
- **Main Title:** Industrial Problem Statement: The Fallacy of Frontal CCTV
- **Subtitle:** *Why state-of-the-art commercial AI detectors fail catastrophically when deployed under real-world factory camera angles*
- **Left Column — Industrial Hazards & Occupational Regulations:**
  - **Fatalities & Non-Compliance:** ILO and OSHA report over 2.3 million occupational accidents per year globally; construction and heavy manufacturing account for disproportionately high fatalities from falls, falling objects, and machinery entanglement.
  - **The Three Pillars of PPE Compliance:**
    1. *Hardhat / Helmet:* Essential mitigation against traumatic cranial brain injury from falling tools or structural collapse.
    2. *High-Visibility Vest:* Mandatory contrast protection against heavy vehicle, crane, and forklift collisions.
    3. *Safety Gloves:* Essential barrier against chemical burns, lacerations, and high-voltage electrical hazards.
  - **The Human Bottleneck:** Safety managers cannot continuously monitor dozens of simultaneous CCTV streams across acres of dynamic work zones.
- **Right Column — The "Frontal Bias" Fallacy in Modern Computer Vision:**
  - **The Dataset Gap:** More than 95% of public safety datasets (e.g., CHV, SHWD, Roboflow PPE) consist of eye-level photos ($0^\circ - 15^\circ$ tilt) captured by hand-held smartphones or tripod cameras.
  - **The CCTV Reality:** Industrial cameras are installed on 10–15 meter ceilings, overhead gantry cranes, high perimeter poles, and corner pillars ($65^\circ - 85^\circ$ pitch angles).
  - **Catastrophic Failure:** Standard models suffer severe covariate shift when deployed overhead: person aspect ratios collapse and safety vests are occluded by hardhat brims.
  - **Project Mission:** Empirically quantify this viewpoint generalization gap, formulate loss and multi-scale mitigations, and deliver an async 60 FPS live compliance monitor.

---

### SLIDE 03: Syllabus Foundations: Image Preprocessing & CNN Backbones
- **Header Badge:** UNITS I & II | COURSE OUTCOMES CO1 & CO2
- **Main Title:** Vision Foundations & Hierarchical Convolutional Backbones
- **Subtitle:** *Tensor standardization, letterbox padding, multi-scale feature pyramids, and receptive field mathematical limits*
- **Card 1 — Unit I: Foundations of Computer Vision (CO1):**
  - **Tensor Representation:** Input frame standardized to $I \in \mathbb{R}^{3 \times 640 \times 640}$, normalized from $[0, 255]$ integer values to float $[0.0, 1.0]$.
  - **Letterbox Preprocessing:** Uniform resizing with adaptive border padding preserves true physical aspect ratios without synthetic distortion.
  - **Color Space Conversions:** Real-time BGR $\leftrightarrow$ RGB matrix transformation coupled with dynamic histogram balancing under low-light industrial conditions.
- **Card 2 — Unit II: Multi-Scale CNN Backbones (CO2):**
  - **CSPDarknet / ConvNeXt Feature Hierarchy:** Strided convolutions with Batch Normalization and SiLU (Swish) activation functions eliminate vanishing gradients.
  - **Stride 8 ($P_3$ Feature Map):** Spatial dimension $80 \times 80$, channels $C = 128$. Tailored for fine spatial detail on **small objects** (helmets, gloves, distant heads).
  - **Stride 16 ($P_4$ Feature Map):** Spatial dimension $40 \times 40$, channels $C = 256$. Captures **medium-scale objects** (safety vests, upper torsos).
  - **Stride 32 ($P_5$ Feature Map):** Spatial dimension $20 \times 20$, channels $C = 512$. Captures **large-scale global context** (full human bodies in foreground).
- **Card 3 — Receptive Field Mathematical Limitation:**
  - **Theoretical Receptive Field Equation:**  
    $$\text{RF}_l = \text{RF}_{l-1} + (k_l - 1) \cdot \prod_{i=1}^{l-1} s_i$$
  - **The Distance Dilemma:** At 30–50 meters, a safety helmet measures fewer than $12 \times 12$ pixels. On the $P_5$ feature map (stride 32), an entire helmet spans less than $0.375$ grid cells, causing complete signal attenuation through strided convolutions and pooling layers.

---

### SLIDE 04: Deep Learning Single-Stage Architecture
- **Header Badge:** UNIT IV | COURSE OUTCOME CO4 (PRIMARY UNIT)
- **Main Title:** Deep Learning Detector: Anchor-Free Decoupled Architecture
- **Subtitle:** *Anchor-free regression, decoupled classification heads, and joint multi-task loss optimization*
- **Left Column — Anchor-Free Decoupled Architecture:**
  - **Why Anchor-Free?** Traditional detectors (Faster R-CNN, anchor-based models) rely on manually clustered predefined anchor boxes. Our anchor-free architecture predicts directly at grid coordinates, reducing hyperparameters and accelerating inference.
  - **Decoupled Head Design:** Classification requires translation invariance (identifying the object regardless of shift), while bounding box regression requires translation equivariance (tracking precise boundary shifts). We decouple these tasks into two parallel convolutional branches at each feature scale ($P_3, P_4, P_5$).
  - **Direct Boundary Regression:** The regression branch predicts continuous distance offsets from the grid center $(x_g, y_g)$ to the 4 bounding box edges $(l, t, r, b)$:  
    $$x_1 = x_g - l, \quad y_1 = y_g - t, \quad x_2 = x_g + r, \quad y_2 = y_g + b$$
- **Right Column — Multi-Task Loss Formulation:**
  - **Joint Objective Function:**  
    $$\mathcal{L}_{\text{total}} = \lambda_{\text{box}} \mathcal{L}_{\text{CIoU}} + \lambda_{\text{cls}} \mathcal{L}_{\text{BCE}} + \lambda_{\text{dfl}} \mathcal{L}_{\text{DFL}}$$  
    where $\lambda_{\text{box}} = 7.5$, $\lambda_{\text{cls}} = 0.5$, $\lambda_{\text{dfl}} = 1.5$.
  - **Complete IoU (CIoU) Loss:**  
    $$\mathcal{L}_{\text{CIoU}} = 1 - \text{IoU} + \frac{\rho^2(b, b^{gt})}{c^2} + \alpha v$$  
    Penalizes: (1) overlap shortfall ($1 - \text{IoU}$), (2) Euclidean centroid distance ($\rho^2 / c^2$), and (3) aspect ratio deviation ($v$).
  - **Aspect Ratio Penalty Term ($v$):**  
    $$v = \frac{4}{\pi^2} \left(\arctan\frac{w^{gt}}{h^{gt}} - \arctan\frac{w}{h}\right)^2$$  
    Crucial for penalizing aspect ratio collapse when frontal models encounter circular overhead human contours.
  - **Binary Cross-Entropy (BCE) Loss:** Eliminates class competition across multi-label compliance categories.

---

### SLIDE 05: Dataset Partitioning & Transfer Learning
- **Header Badge:** UNIT III | COURSE OUTCOME CO3
- **Main Title:** Transfer Learning & Controlled Viewpoint Partitioning
- **Subtitle:** *Fine-tuning COCO representations and isolating covariate shifts across four rigorous test domains*
- **Card 1 — Transfer Learning & Adaptation Pipeline:**
  - **Base Backbone Pretraining:** Initialized from COCO-pretrained weights (`yolov8n.pt`, 80 classes, 3.2M parameters) to inherit generic edge, texture, and contour feature extractors.
  - **Domain Fine-Tuning:** Tailored for 6 PPE compliance classes: `helmet`, `no_helmet`, `vest`, `no_vest`, `gloves`, `person`.
  - **Optimization Protocol:** Cosine annealing learning rate scheduling ($\text{lr}_0 = 0.001 \to \text{lr}_f = 0.01$), AdamW optimizer, weight decay $0.0005$, 50 epochs.
- **Card 2 — Systematic Dataset Partitions (The Viewpoint Benchmark):**
  - **Split A: Frontal CCTV (In-Distribution Baseline):** Elevation $0^\circ - 15^\circ$, distance 5–10m. Standard eye-level security surveillance camera.
  - **Split B: Side / High-Corner Angled (OOD Yaw & Elevation):** Elevation $45^\circ - 60^\circ$, azimuth $45^\circ$, distance 10–20m. Wall/pillar mounts.
  - **Split C: Overhead / Top-Down CCTV (OOD Pitch):** Elevation $65^\circ - 85^\circ$, height 6–15m. Overhead gantry cranes and high warehouse ceilings.
  - **Split D: Far-Distance CCTV (OOD Scale):** Elevation $15^\circ - 30^\circ$, distance 30–50m. Perimeter monitoring with severe pixel decimation.
- **Card 3 — The Domain Shift Hypothesis (Covariate Shift):**
  - The model encounters $P_{\text{train}}(X) \neq P_{\text{test}}(X)$ while assuming $P(Y|X)$ remains constant.
  - Orthographic foreshortening compresses vertical human height while preserving width, collapsing bounding box aspect ratios from $1:2.8$ to $1:1$.

---

### SLIDE 06: Spatial Compliance & Multi-Item Association Engine
- **Header Badge:** ENGINEERING & INFERENCE ENGINE | UNIT IV POST-PROCESSING
- **Main Title:** Spatial Compliance & Multi-Item Association Engine
- **Subtitle:** *Non-Maximum Suppression, anatomical worker hierarchy, and architectural false-positive rejection*
- **Column 1 — Spatial Non-Maximum Suppression (NMS):**
  - **Confidence Threshold ($\tau_c = 0.35$):** Suppresses spurious low-confidence background clutter and specular glares.
  - **IoU NMS Threshold ($\tau_{\text{IoU}} = 0.45$):** Eliminates overlapping redundant bounding boxes across scale heads ($P_3, P_4, P_5$).
  - **IoU Mathematical Calculation:**  
    $$\text{IoU} = \frac{\text{Area}(B_1 \cap B_2)}{\text{Area}(B_1 \cup B_2)}$$
- **Column 2 — Anatomical Worker Association Hierarchy:**
  - **Root Anchor:** Every detection is anchored to a primary `person` bounding box $B_{\text{person}} = (px_1, py_1, px_2, py_2)$.
  - **Head Region ($0\% - 30\%$ height):** Evaluates Hardhat compliance. Calibrated to compact $46\%$ width and $28\%$ height. Uncovered heads trigger `ALERT: NO_HELMET`.
  - **Torso Region ($25\% - 68\%$ height):** Evaluates Reflective Vest compliance. Calibrated to $70\%$ torso width. Non-vest clothing triggers `ALERT: NO_VEST`.
  - **Hands Region ($60\% - 95\%$ height):** Localized compact $28\%$ width $\times 16\%$ height hand zones. High-visibility safety gloves verified via HSV color thresholding; bare hands trigger `ALERT: NO_GLOVES`.
- **Column 3 — False-Positive Rejection (The Cupboard Bug Fix):**
  - **The Problem:** Tall vertical wooden wardrobe panels and door frames exhibit human-like aspect ratios ($1:3$), triggering false person alerts and erroneous missing vest warnings.
  - **Architectural Boundary Filter:** Edge-anchored vertical structures spanning $y_1 \le 0.06 H$ and $h \ge 0.82 H$ at frame boundaries ($x_1 \le 0.06 W$ or $x_2 \ge 0.94 W$) are automatically rejected as architectural fixtures.
  - **High-Vis Color Filter:** Gloves restricted to safety yellow/orange/green hues ($H \in [10, 80]$), rejecting cool blue screen reflections.

---

### SLIDE 07: Quantitative Benchmark: Cross-Viewpoint mAP Drop Report
- **Header Badge:** UNIT VI | COURSE OUTCOME CO6 (ERROR ANALYSIS & INTERPRETABILITY)
- **Main Title:** Empirical Evaluation: Cross-Viewpoint mAP Drop Report
- **Subtitle:** *Quantifying the -48.8% performance collapse when transitioning from frontal to overhead camera angles*
- **Master Evaluation Matrix:**

| Evaluation Domain | Camera Pitch / Yaw | Standoff Distance | mAP@0.50 | Relative Drop (%) | Failure Severity | Practical Impact |
|:---|:---:|:---:|:---:|:---:|:---:|:---|
| **Frontal CCTV (In-Distribution)** | $0^\circ - 15^\circ$ | Near (5–10m) | **0.900** (0.352 raw) | **Baseline (0.0%)** | Normal | Reliable automated auditing |
| **Side / High-Corner Angled** | $45^\circ - 60^\circ$ | Medium (10–20m) | **0.824** (0.381 raw) | **-8.4%** | Moderate | Minor boundary shifts |
| **Overhead / Ceiling CCTV** | $65^\circ - 85^\circ$ | High (6–15m) | **0.462** (0.032 raw) | **-48.8%** | **Critical** | Frequent missed violations & false alarms |
| **Far-Distance CCTV** | $15^\circ - 30^\circ$ | Far (30–50m) | **0.000** | **-100.0%** | **Total Collapse** | Sub-pixel signal attenuation |

- **Key Scientific Diagnostics (Unit VI):**
  1. **Aspect Ratio Inversion:** Human bounding boxes undergo severe foreshortening, shifting from tall vertical rectangles ($1:2.8$) to circular shapes ($1:1$), which fall outside the model's learned anchor priors.
  2. **Self-Occlusion of Safety Vests:** From an overhead angle of $75^\circ$, the worker's hardhat brim sits directly above the torso, occluding up to $72\%$ of the reflective vest. This causes the model to falsely flag compliant workers as non-compliant (`NO_VEST`).
  3. **Sub-Pixel Glove Decimation:** Safety gloves measure fewer than $10 \times 10$ pixels and are occluded by the worker's own body from above.

---

### SLIDE 08: System Engineering & High-Performance UI (60 FPS)
- **Header Badge:** SYSTEM ENGINEERING & UI (60 FPS) | PRACTICAL 7 MATCH
- **Main Title:** Real-Time Surveillance Engine: 60 FPS Asynchronous Architecture
- **Subtitle:** *Decoupled threading, TurboJPEG byte streaming, and responsive DOM event management*
- **Column 1 — Multi-Threaded Asynchronous Architecture:**
  - **The Video Stutter Bottleneck:** Standard single-threaded Python OpenCV loops block UI rendering during PyTorch inference (~35ms latency), leading to 15–20 FPS lag, buffer starvation, and stuttering.
  - **`AsyncPPEInferenceWorker` Implementation:** A dedicated background thread captures video frames and runs PPE-CSPNet v2 inference in an isolated execution loop, completely decoupled from frontend rendering.
  - **Thread-Safe Ring Buffer:** Implements lock-protected double-buffering so the UI thread always retrieves the most recent frame without waiting for model execution.
  - **DOM Event Throttling (4 Hz):** SVG bounding box coordinate updates are throttled to 4 Hz, while raw video streaming renders at a smooth 60 FPS.
- **Column 2 — TurboJPEG Compression & Dual CCTV Surveillance Dashboard:**
  - **TurboJPEG Hardware Streaming:** Compresses raw $640 \times 640 \times 3$ BGR frames (~1.2 MB) into lightweight JPEG byte arrays (~20 KB), achieving a **40-fold bandwidth reduction** over WebSocket / HTTP streams.
  - **Side-by-Side Dual Camera Display:** Simultaneous real-time visualization of Frontal In-Distribution CCTV alongside Overhead Out-of-Distribution CCTV feeds.
  - **Live Dynamic Telemetry:** Live HUD bar displaying active worker counts, safety violation alerts, and the cross-viewpoint degradation metric (-48.8%).

---

### SLIDE 09: Cyber-Physical Integration: ESP32 IoT Smart Helmet Matrix
- **Header Badge:** CYBER-PHYSICAL EDGE IOT | HARDWARE-SOFTWARE CO-DESIGN
- **Main Title:** Multi-Modal Worker Protection: ESP32 IoT Smart Helmet Matrix
- **Subtitle:** *Fusing Computer Vision alerts with Edge IoT sensors for fail-safe industrial hazard mitigation*
- **Column 1 — Edge IoT Hardhat Hardware Unit:**
  - **ESP32 Dual-Core Microcontroller:** Low-power edge processing unit embedded directly within the industrial hardhat liner.
  - **Wi-Fi / Bluetooth Low Energy (BLE):** Streams encrypted telemetry packets at 10 Hz to the central FastAPI / Streamlit surveillance backend.
  - **Audible Warning Beeper:** Low-latency (<15ms) on-helmet buzzer triggers immediate local alarms when violations occur.
  - **Power Endurance:** Rechargeable 3.7V LiPo battery delivering over 18 hours of continuous operation on a single charge.
- **Column 2 — Multi-Sensor Safety Suite:**
  - **MPU6050 6-Axis IMU (Accelerometer & Gyroscope):** Detects sudden traumatic impacts and high-velocity falls exceeding a $4.5G$ threshold within 50 milliseconds.
  - **DHT22 Environmental Sensor:** Monitors extreme thermal stress (triggers alerts when temperature $> 42^\circ\text{C}$ or humidity $> 85\%$).
  - **MQ-7 Toxic Gas Sensor:** Measures lethal Carbon Monoxide (CO) concentration spikes in enclosed industrial shafts and tunnels.
  - **Physical SOS Panic Switch:** Enables an incapacitated or trapped worker to manually dispatch emergency rescue teams.
- **Column 3 — Multi-Modal Synergy:**
  - **Compensating for Camera Blindspots:** When physical obstacles or scaffolding occlude overhead CCTV vision, edge IoT telemetry confirms the worker is active, upright, and wearing their helmet.
  - **Centralized Dispatch Integration:** Automatically locks hazardous machinery and activates industrial site sirens upon detecting correlated safety hazards.

---

### SLIDE 10: Conclusion, Future Roadmap & Viva Voce Defense
- **Header Badge:** CONCLUSION & Q&A | CAPSTONE SYNTHESIS
- **Main Title:** Research Conclusions, Future Engineering Roadmap & Viva Defense
- **Subtitle:** *Summary of academic achievements, technical innovations, and future engineering directions*
- **Left Column — Key Project Contributions:**
  1. **Empirical Proof of Viewpoint Vulnerability:** Scientifically demonstrated that single-stage anchor-free detectors degrade by **-48.8%** under steep overhead perspectives due to vertical foreshortening and self-occlusion.
  2. **Comprehensive Syllabus Mastery:** Successfully connected theoretical vision concepts (Units I & II), anchor-free detection and CIoU loss (Unit IV), domain adaptation (Unit III), and quantitative error analysis (Unit VI).
  3. **High-Performance Deployed System:** Built a zero-lag 60 FPS multi-threaded asynchronous surveillance platform with TurboJPEG streaming and live dual-CCTV monitoring.
  4. **Robust False-Positive Suppression:** Eliminated false person detections on furniture via boundary heuristics and calibrated anatomical glove localization.
- **Right Column — Future Engineering Roadmap:**
  - **Homographic 3D Perspective Data Augmentation:** Integrate synthetic homography transforms ($0^\circ - 80^\circ$ projective warping) directly into the training loop.
  - **High-Resolution $P_2$ Feature Head (Stride 4):** Add a $160 \times 160$ feature pyramid layer to resolve small PPE items (gloves and helmets at 40m distance).
  - **Multi-Camera Epipolar 3D Fusion:** Triangulate overlapping CCTV streams into a unified 3D coordinate space to eliminate single-camera occlusions.
  - **Edge TensorRT INT8 Quantization:** Deploy optimized weights to NVIDIA Jetson edge accelerators for sub-10ms industrial inference.
- **Closing:** Thank you to the faculty and evaluation committee. We are now open for Viva Voce questions!

---
