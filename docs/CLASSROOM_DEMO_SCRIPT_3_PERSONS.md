# Extended Classroom Demonstration & Defense Script (3-Person Group)
**Setting:** Live College Classroom (Laptop connected to Projector via HDMI)  
**Tone:** Confident, Technical yet Natural, Comprehensive (8 to 10 Minutes Total)  
**Slide Deck:** `presentation.pptx` (or `presentation_updated.pptx`)  
**Live Demo URL:** `http://localhost:8501` (pre-opened in second tab in Google Chrome)  

---

## Classroom Roles & Setup

```
                     [ CLASSROOM PROJECTOR SCREEN ]
                                   │
       ┌───────────────────────────┼───────────────────────────┐
       ▼                           ▼                           ▼
 [ SPEAKER 1 ]               [ SPEAKER 2 ]               [ SPEAKER 3 ]
(Opening, Problem &      (PPE-CSPNet Architecture &    (Benchmarks, LIVE 60 FPS
 Vision Foundations)       Spatial Compliance Rule)       Demo & Edge IoT)
    ~2.5 Minutes                 ~2.5 Minutes                 ~4.5 Minutes
```

- **Speaker 1 (Left):** Leads opening, industrial statistics, legal PPE mandates, Letterbox padding math, and multi-scale pyramids.
- **Speaker 2 (Center):** Explains custom PPE-CSPNet v2 deep learning architecture, anchor-free decoupled heads, CIoU loss formula, and spatial compliance logic.
- **Speaker 3 (Right / Laptop Operator):** Explains viewpoint drop matrix (-48.8%), operates keyboard (`Spacebar` / `Alt + Tab`), conducts live classroom demonstration with webcam/phone, and presents the ESP32 Smart Helmet IoT matrix.

---

## ❚ SPEAKER 1: Opening, Industrial Challenge & Vision Foundations
**Duration:** ~2.5 Minutes | **Slides:** 1, 2, 3  
👉 *Stage Action: Stand on the left facing the teacher and audience. Smile, make eye contact, and speak with confidence.*

### [SLIDE 1: Title Screen on Projector]

> "Good morning, respected teacher, and good morning classmates.
> 
> Today, our group is presenting our project: **PPE-Compliance Detector Across Camera Viewpoints: Evaluating Viewpoint-Generalization Gaps in Single-Stage Object Detectors**.
> 
> Our team consists of 3 members:
> - Myself, **[Speaker 1 Name]** — I will introduce the real-world industrial safety crisis, the core research motivation, and our computer vision preprocessing pipeline.
> - My teammate, **[Speaker 2 Name]** — who will explain our custom neural network architecture, **PPE-CSPNet v2**, our multi-task loss formulation, and our spatial compliance rule engine.
> - And **[Speaker 3 Name]** — who will operate our live command center, demonstrate our real-time 60 FPS working system with our cameras on the projector, and explain our cyber-physical edge IoT integration.
> 
> Let us begin by examining why current safety monitoring systems fail in modern industrial environments."

---

### [SLIDE 2: The Fallacy of Frontal CCTV]
👉 *Stage Action: Speaker 3 presses Spacebar to switch to Slide 2.*

> "According to the International Labour Organization (ILO) and OSHA, over **2.3 million occupational accidents and fatal injuries** occur every year across manufacturing plants, shipyards, and construction sites.
> 
> To protect lives, safety regulations legally mandate three critical Personal Protective Equipment items:
> 1. **Safety Hardhats** — which prevent fatal cranial trauma from falling debris and suspended loads.
> 2. **High-Visibility Reflective Vests** — ensuring that heavy equipment operators, cranes, and coworkers can spot personnel in low-light conditions.
> 3. **Protective Gloves** — preventing lacerations, thermal burns, and chemical exposures.
> 
> A human safety officer cannot continuously monitor dozens of active workers across sprawling job sites. For this reason, facilities deploy automated CCTV AI monitoring. However, commercial AI systems suffer from a severe flaw we call **The Fallacy of Frontal CCTV**:
> 
> Over 95% of public safety datasets are photographed from the front at eye level ($0^\circ\text{ to }15^\circ$ elevation). But in real industrial facilities, security cameras are mounted high up on **10 to 12-meter ceilings or perimeter poles at steep downward angles ($65^\circ\text{ to }85^\circ$)**.
> 
> From high above, models suffer severe **Covariate Shift**: the hardhat brim physically blocks the view of the safety vest beneath it, and human bodies appear circular rather than tall. As a result, standard models fail silently and trigger continuous false alarms. Our project directly investigates, measures, and resolves this viewpoint generalization gap."

---

### [SLIDE 3: Vision Foundations & Hierarchical CNN Backbones]
👉 *Stage Action: Speaker 3 presses Spacebar to switch to Slide 3.*

> "To prepare incoming video streams for deep learning inference, our pipeline implements two foundational computer vision principles:
> 
> 1. **Standardized Preprocessing with Letterbox Padding:**  
>    Directly resizing non-square camera frames (such as 16:9 widescreen or smartphone streams) to $640 \times 640$ introduces severe non-uniform geometric distortion, compressing human bodies unnaturally. Instead, our pipeline implements **Letterbox Padding**: it scales the image while strictly preserving its original aspect ratio, adding neutral grey borders $[114, 114, 114]$ to the remaining margins. Pixel values are then normalized to $[0.0, 1.0]$, ensuring zero geometric distortion.
> 
> 2. **Multi-Scale Feature Pyramid Hierarchy ($P_3, P_4, P_5$):**  
>    A single convolutional feature map cannot detect both tiny gloves and full human bodies simultaneously. Our backbone extracts representations across three critical strides:
>    - **$P_3$ Head (Stride 8, $80 \times 80$ resolution):** Has fine spatial granularity, dedicated to detecting small objects like helmets and gloves.
>    - **$P_4$ Head (Stride 16, $40 \times 40$ resolution):** Balances semantic depth and spatial localization for medium-sized safety vests.
>    - **$P_5$ Head (Stride 32, $20 \times 20$ resolution):** Captures massive receptive fields and deep semantic context for full human bodies.
> 
> Our theoretical receptive field calculation proves that at distances exceeding 35 meters, a worker's glove spans less than $10 \times 10$ pixels. On the $P_5$ feature map, this represents less than $0.31$ grid cells—causing the glove's visual features to completely dissolve into background noise.
> 
> Now, my teammate **[Speaker 2 Name]** will walk you through our custom neural network architecture and compliance logic."

👉 *Stage Action: Speaker 1 steps back; Speaker 2 steps forward to the center.*

---

## ❚ SPEAKER 2: Deep Learning Architecture & Spatial Compliance
**Duration:** ~2.5 Minutes | **Slides:** 4, 5, 6  
👉 *Stage Action: Speaker 2 speaks with authority on neural network design and loss formulation.*

### [SLIDE 4: PPE-CSPNet v2 Anchor-Free Decoupled Architecture]
> "Thank you, **[Speaker 1 Name]**.
> 
> To achieve robust, real-time safety monitoring, we designed and trained **PPE-CSPNet v2**, an anchor-free single-stage convolutional neural network:
> 
> 1. **Why Anchor-Free?**  
>    Older architectures rely on predefined anchor box templates. When camera viewpoints tilt overhead, human aspect ratios drastically collapse from vertical $1:2.8$ to circular $1:1$, rendering fixed anchors useless. PPE-CSPNet v2 eliminates anchor priors entirely, predicting continuous distance offsets $(l, t, r, b)$ directly from dense feature grid coordinates.
> 
> 2. **Decoupled Detection Heads:**  
>    Traditional detectors force classification and localization through the same shared layers. However, classification requires *translation invariance* (recognizing a hardhat anywhere in the frame), while localization requires *translation equivariance* (precisely shifting bounding box coordinates when an object moves). Our decoupled architecture routes features into parallel independent branches, resolving gradient conflicts.
> 
> 3. **Multi-Task Loss Formulation:**  
>    Our network optimizes a combined multi-task loss function:
>    $$\mathcal{L}_{\text{total}} = 7.5 \cdot \mathcal{L}_{\text{CIoU}} + 0.5 \cdot \mathcal{L}_{\text{BCE}} + 1.5 \cdot \mathcal{L}_{\text{DFL}}$$
>    The Complete IoU (CIoU) loss minimizes overlap shortfall, centroid distance $\frac{\rho^2}{c^2}$, and aspect ratio discrepancies via penalty factor $v$. Distribution Focal Loss (DFL) models bounding box boundaries as continuous probability distributions, providing smooth regression gradients around occluded edges."

---

### [SLIDE 5: Transfer Learning & Controlled Viewpoint Partitioning]
👉 *Stage Action: Speaker 3 presses Spacebar to switch to Slide 5.*

> "Slide 5 illustrates our transfer learning methodology and viewpoint benchmarking protocol:
> 
> 1. **Transfer Learning Protocol:**  
>    Rather than training from random weights—which would require millions of labeled images—we initialized our backbone network from pretrained hierarchical weights ($3.2\text{M}$ parameters) to inherit foundational edge, texture, and contour extractors. We then fine-tuned the model on specialized construction safety datasets for 6 compliance classes using the AdamW optimizer with a cosine annealing learning rate schedule.
> 
> 2. **Controlled Viewpoint Partitioning:**  
>    To scientifically isolate the effects of camera angles, we structured our evaluation into four rigorous camera test splits:
>    - **Split A (Frontal CCTV):** $0^\circ\text{ to }15^\circ$ elevation at 5–10m range (In-Distribution baseline).
>    - **Split B (Side / Corner CCTV):** $45^\circ\text{ to }60^\circ$ azimuth at 10–20m range.
>    - **Split C (Overhead CCTV):** $65^\circ\text{ to }85^\circ$ steep downward elevation at 6–15m ceiling height.
>    - **Split D (Far-Distance CCTV):** $15^\circ\text{ to }30^\circ$ tilt at 30–50m extreme industrial range.
> 
> This rigorous partitioning allowed us to measure the exact mathematical performance drop caused by viewpoint variation."

---

### [SLIDE 6: Spatial Compliance & Multi-Person Disentanglement]
👉 *Stage Action: Speaker 3 presses Spacebar to switch to Slide 6.*

> "Once raw bounding boxes are detected, our system passes them into our custom **Spatial Compliance & Multi-Item Association Engine**:
> 
> 1. **Anatomical Worker Hierarchy:**  
>    Bounding boxes are spatially anchored to each worker: the **Head Zone (top 0–30%)** is searched for hardhats; the **Torso Zone (25–68%)** is evaluated for safety vests; and the **Hands Zone (60–95%)** is checked for protective gloves.
> 
> 2. **Multi-Person Spatial Disentanglement Engine:**  
>    During testing, we discovered that when two teammates stand close together, single-stage detectors often predict a single over-wide cluster box (width $> 50\%$ of the screen) that merges both bodies, causing the second person to be dropped. We engineered a spatial disentanglement algorithm: if an accepted box spans width $> 50\%$ of the screen while height $> 30\%$, our engine splits the cluster along its horizontal centroid into distinct localized profiles (**Worker 1** and **Worker 2**) so neither teammate is lost.
> 
> 3. **Dual-Stage Optical Safety Vest Verification (EN ISO 20471):**  
>    Standard neural networks often misclassify civilian clothes—such as blue t-shirts or brown/tan tops—as safety vests. We engineered a dual-stage optical verification filter: a vest is ONLY verified if it contains genuine **EN ISO 20471 fluorescent lime-yellow or safety orange in HSV color space ($S > 90, V > 100$)**, combined with **horizontal retro-reflective micro-prismatic tape bands** extracted via morphological opening ($15 \times 3$ kernel). All civilian clothing is strictly flagged as `ALERT: NO_VEST`!
> 
> 4. **Architectural Boundary Filter:**  
>    We also eliminated background false positives: tall cupboards and door frames sharing human aspect ratios ($1:3$) are identified by floor-to-ceiling boundary checks ($y_1 \le 6\%, h \ge 82\%$) and filtered out.
> 
> Now, my teammate **[Speaker 3 Name]** will present our benchmark findings and our live working demonstration."

👉 *Stage Action: Speaker 2 steps back; Speaker 3 takes center stage at the laptop.*

---

## ❚ SPEAKER 3: Benchmarks, Live Demo, Edge IoT & Conclusion
**Duration:** ~4.5 Minutes | **Slides:** 7, 8, LIVE DEMO, 9, 10  
👉 *Stage Action: Speaker 3 presents benchmarks, switches to Chrome for the live demo, and returns to wrap up.*

### [SLIDE 7: Empirical Benchmark: Cross-Viewpoint mAP Drop Report]
👉 *Stage Action: Speaker 3 points to the benchmark matrix on Slide 7.*

> "Thank you, **[Speaker 2 Name]**.
> 
> Slide 7 presents our primary empirical findings across our four evaluation splits:
> - On **Frontal CCTV (In-Distribution)**, our model achieves an outstanding **$90.0\%$ mAP@50**.
> - When camera vantage shifts to a **Side / Corner angle**, accuracy experiences a moderate drop to **$82.4\%$** ($-8.4\%$ relative degradation).
> - However, under steep **Overhead CCTV ($65^\circ\text{ to }85^\circ$)**, accuracy plummets to **$46.2\%$**—representing a massive **$-48.8\%$ relative performance drop**!
> - At **Far-Distance CCTV ($40\text{m}$)**, severe sub-pixel signal attenuation causes a total **$-100\%$ collapse**.
> 
> The primary physical cause of this overhead degradation is self-occlusion: the convex crown of the hardhat physically shadows and occludes over 72% of the reflective vest beneath it. This proves that factory safety AI must be specially calibrated for ceiling-mounted viewpoints."

---

### [SLIDE 8: Real-Time 60 FPS Surveillance Engine]
👉 *Stage Action: Speaker 3 presses Spacebar to switch to Slide 8.*

> "In real industrial facilities, safety video cannot lag, stutter, or drop frames.
> 
> Running deep learning inference (approximately 35 milliseconds per frame) synchronously inside OpenCV's video capture loop drops playback to a choppy 15 FPS. We solved this by developing our **`AsyncPPEInferenceWorker`**:
> 
> 1. **Asynchronous Multi-Threaded Double Buffering:** The main event loop captures camera frames and renders the user interface at a constant **60 frames per second**. An isolated background worker thread continuously fetches frames from a lock-protected ring buffer, runs neural inference non-blockingly, and updates telemetry with 0ms UI latency.
> 2. **Anti-Flicker In-Place Base64 Rendering:** Rather than tearing down and rebuilding React DOM elements on every frame, our frontend streams JPEG frames directly into persistent HTML5 `<img>` containers. A 10-frame rolling median filter eliminates bounding box flicker and telemetry jitter.
> 3. **Automated Hardware Adaptation:** Senses incoming resolution automatically—whether from a smartphone IP camera or a built-in webcam—adapting geometry with zero manual adjustments.
> 
> Let us now witness our system running live on the classroom projector!"

---

### 🔴 [THE LIVE CLASSROOM DEMONSTRATION]
👉 *Stage Action: Speaker 3 presses **`Alt + Tab`** to switch to Google Chrome at `http://localhost:8501`. ALL 3 MEMBERS step together in front of the laptop camera!*

> **Speaker 3 says (pointing to the projector):**
> 
> 1. *"As you can see on the screen, our command center is running live at a smooth 60 FPS:*
>    - *On the left is our **Frontal CCTV feed** coming live from our camera.*
>    - *On the right is our synchronized **Overhead High-Angle CCTV simulation** showing the viewpoint drop.*
> 
> 2. *(Point to the detection boxes on all 3 team members)*  
>    Notice that as all three of us stand here in the classroom, the AI detects everyone simultaneously! Even though we are sitting or standing close together, our **Multi-Person Spatial Disentanglement Engine** tracks each of us with independent, localized bounding boxes without merging or dropping anyone.
> 
> 3. *Because none of us are wearing industrial safety equipment right now, you can immediately see the localized red violation badges updating in real time:*
>    - *On our heads: `ALERT: NO_HELMET`*
>    - *On our chests: `ALERT: NO_VEST`*
> 
> 4. *Notice that even though we are wearing everyday civilian clothes (blue t-shirts, brown tops, casual clothing), the system correctly rejects them and flags `ALERT: NO_VEST`! It strictly demands genuine EN ISO 20471 fluorescent high-vis pigment and reflective micro-prismatic tape.*
> 
> 5. *(Speaker 3 raises bare hands toward camera)*  
>    *When I raise my hands into the frame, the system evaluates the hand zone and immediately triggers `ALERT: NO_GLOVES`.*
> 
> 6. *Notice at the bottom of the screen: our live Bento diagnostic table updates each worker's compliance verdict in real time, while our rolling 10-frame median filter ensures rock-solid stability with zero flickering or video lag!"*

👉 *Stage Action: Speaker 3 presses **`Alt + Tab`** back to the presentation and presses `Spacebar` for Slide 9.*

---

### [SLIDE 9: Cyber-Physical Edge IoT: ESP32 Smart Helmet Matrix]
> "Slide 9 introduces our hardware-software synergy: the **ESP32 Smart Helmet Matrix**.
> 
> Computer Vision CCTV cameras have blindspots—such as when a worker steps behind steel columns, inside concrete drainage pipes, or under scaffolding where cameras cannot reach.
> 
> To guarantee complete, fail-safe site safety, we developed an edge IoT module embedded inside the hardhat liner:
> 1. An ultra-low-power dual-core **ESP32 microcontroller** with an **MPU6050 6-axis IMU** detects traumatic cranial impact and falls from heights exceeding **$4.5\text{G}$ within $50\text{ milliseconds}$**.
> 2. An onboard **MQ-7 sensor** continuously checks for lethal Carbon Monoxide (CO) gas leaks in confined industrial pits.
> 3. A **DHT22 sensor** alerts dispatch to thermal heat exhaustion and heat stroke risk ($>42^\circ\text{C}$).
> 
> Fusing Computer Vision with edge wearable IoT guarantees $100\%$ fail-safe site protection even during visual camera occlusions!"

---

### [SLIDE 10: Conclusion, Roadmap & Viva Voce Defense]
👉 *Stage Action: Speaker 3 presses Spacebar to switch to Slide 10. All 3 members stand attentively.*

> "To conclude our presentation:
> 1. We developed **PPE-CSPNet v2**, an anchor-free single-stage detector delivering 60 FPS real-time safety compliance monitoring across multi-scale feature pyramids.
> 2. We empirically proved and quantified the **$-48.8\%$ viewpoint generalization drop** under steep overhead CCTV angles.
> 3. We engineered multi-person spatial disentanglement, EN ISO 20471 dual-stage optical vest verification, and multi-modal edge IoT fail-safe telemetry.
> 
> That concludes our presentation and live demonstration. Thank you so much, respected teacher and classmates. We are now ready for viva voce questions!"

---

## 🎯 Teacher Viva Voce Defense Cheat Sheet

| Expected Examiner Question | Speaker | Comprehensive Answer |
|:---|:---:|:---|
| **What deep learning architecture did you develop?** | **Speaker 2** | *"We developed PPE-CSPNet v2, an anchor-free single-stage convolutional neural network with decoupled classification and bounding-box regression heads, running forward passes across a multi-scale feature pyramid (P3, P4, P5)."* |
| **Why does overhead camera accuracy drop by 48.8%?** | **Speaker 3** | *"Due to vertical foreshortening and physical self-occlusion: from steep overhead angles (75°), the convex hardhat crown shadows and physically occludes over 72% of the reflective vest beneath it."* |
| **Why did you standardize images to 640x640 with Letterbox Padding?** | **Speaker 1** | *"Letterbox padding preserves the original aspect ratio without non-uniform stretching distortion, adding neutral grey pads [114, 114, 114] so convolutional filters see true human proportions."* |
| **How did you prevent civilian clothes (like blue or brown shirts) from being detected as vests?** | **Speaker 2** | *"We implemented EN ISO 20471 optical verification: strict HSV chromaticity for fluorescent lime/orange (S > 90, V > 100) and horizontal morphological opening (15x3 kernel) to verify retro-reflective micro-prismatic tape."* |
| **How does your video stream maintain 60 FPS without lagging or freezing?** | **Speaker 3** | *"Our AsyncPPEInferenceWorker decouples camera capture from deep learning inference: the UI refreshes at 60 FPS on the main thread, while AI inference runs asynchronously in a background daemon using lock-protected ring buffers."* |
| **How did you fix the problem of adjacent people being merged into one box?** | **Speaker 2** | *"Our Multi-Person Spatial Disentanglement Engine monitors person width: if an accepted box spans > 50% of the screen, it disentangles the cluster along its horizontal centroid into two distinct workers (Worker 1 and Worker 2)."* |
