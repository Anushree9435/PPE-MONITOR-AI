# 3-Person Group Presentation & Live Demonstration Script
**Project Title:** PPE-Compliance Detector Across Camera Viewpoints: Evaluating Viewpoint-Generalization Gaps in Single-Stage Detectors  
**Course:** Enterprise AI: Deep Learning for Computer Vision (B.Tech 5th Semester)  
**Total Target Duration:** 10 – 12 Minutes  
**Slide Deck:** 10 Slides (`presentation.pptx` / `docs/PPE_Viewpoint_Detection_10_Slides.pptx` / `docs/presentation_slides.html`)  

---

## Group Roles & Timeline Breakdown

```
[0:00 - 3:30] SPEAKER 1: Lead / Industrial Problem & Foundations (Slides 1, 2, 3)
     │
     └──> [3:30] Verbal Handoff to Speaker 2
           │
[3:30 - 7:00] SPEAKER 2: Deep Learning Architect & Training Pipeline (Slides 4, 5, 6)
     │
     └──> [7:00] Verbal Handoff to Speaker 3
           │
[7:00 - 11:30] SPEAKER 3: Benchmark Lead, Live Demo & Cyber-Physical IoT (Slides 7, 8, LIVE DEMO, 9, 10)
     │
     └──> [11:30] Conclusion & Open Floor for Viva Voce Q&A
```

| Member | Role | Assigned Slides | Key Technical Responsibilities |
|:---|:---|:---:|:---|
| **Speaker 1** | **Project Lead / Problem & Foundations** | **Slides 1, 2, 3** | Team Introduction, Industrial Hazard Statistics, The "Frontal Bias" Fallacy, Syllabus Units I & II Mapping, Image Preprocessing, CNN Backbones, Receptive Field Mathematical Limits. |
| **Speaker 2** | **Deep Learning Architect** | **Slides 4, 5, 6** | Unit IV Anchor-Free Decoupled Architecture, Multi-Task Loss Formulation ($\mathcal{L}_{\text{CIoU}} + \mathcal{L}_{\text{BCE}} + \mathcal{L}_{\text{DFL}}$), Unit III Transfer Learning & Covariate Shift Partitions, Anatomical Worker Hierarchy, False-Alarm Filtering. |
| **Speaker 3** | **Benchmark Lead & Systems** | **Slides 7, 8, Live Demo, 9, 10** | Unit VI Out-of-Distribution Benchmark Report (-48.8% mAP Drop), 60 FPS Multi-Threaded Engine, **Live Webcam & Dual CCTV Demonstration**, ESP32 IoT Smart Hardhat, Future Engineering Scope & Q&A. |

---

## Word-for-Word Presentation Script

---

### SPEAKER 1 (Lead / Industrial Problem & Theoretical Foundations)
**Duration:** ~3 Minutes 30 Seconds  
**Slides Covered:** Slide 1, Slide 2, Slide 3  

#### [SLIDE 01: Title & Capstone Project Overview]
*(Speaker 1 stands upright, speaks with clarity, and gestures toward the title slide)*

> "Respected faculty, course instructor, and external examiners, a very good morning. 
> 
> Today, our group presents our B.Tech 5th Semester Capstone project in **Enterprise AI: Deep Learning for Computer Vision**: titled **'PPE-Compliance Detector Across Camera Viewpoints: Evaluating Viewpoint-Generalization Gaps in Single-Stage Detectors'**.
> 
> Our group consists of three members:
> - Myself, **[Your Name / Speaker 1]**, serving as Project Lead, covering the industrial problem formulation and vision foundations under Units I and II.
> - My teammate, **[Speaker 2's Name]**, our Deep Learning Architect, who will explain our single-stage anchor-free model architecture, multi-task loss functions, and spatial compliance logic under Units III and IV.
> - And our teammate, **[Speaker 3's Name]**, who will present our empirical benchmark results under Unit VI, lead our **live real-time 60 FPS system demonstration**, and demonstrate our ESP32 IoT smart hardhat integration.
> 
> Let us begin with the real-world industrial context that motivated this research."

---

#### [SLIDE 02: Industrial Problem Statement & Motivation]
*(Speaker 1 advances to Slide 2)*

> "In heavy construction and manufacturing environments, Personal Protective Equipment—specifically **Hardhats, High-Visibility Safety Vests, and Protective Gloves**—is legally mandated by international safety bodies such as OSHA and the ILO to protect workers from fatal cranial impacts, vehicle collisions, and hazardous lacerations. Despite strict regulations, manual safety compliance auditing across sprawling industrial sites is impossible for human safety officers to execute continuously.
> 
> Computer vision offers an automated solution. However, contemporary commercial AI surveillance platforms suffer from a critical vulnerability that we term the **'Frontal Bias Fallacy'**.
> 
> Over 95% of benchmark safety datasets—such as CHV, SHWD, and Roboflow PPE—are captured from eye-level, frontal vantage points with camera tilt angles between 0 and 15 degrees. But in real factories and construction zones, security cameras are mounted on 12-meter ceilings, crane booms, and corner pillars at steep downward angles between 65 and 85 degrees.
> 
> When state-of-the-art object detectors trained on frontal images are deployed to overhead cameras, they suffer a severe performance collapse. Workers' vertical aspect ratios compress, safety vests disappear underneath hardhat brims, and commercial alerting systems either spam false alarms or miss non-compliant workers entirely.
> 
> Our objective is twofold: first, to scientifically quantify this viewpoint generalization gap across controlled camera angles, and second, to engineer an end-to-end, real-time 60 FPS compliance engine capable of robust multi-item PPE verification."

---

#### [SLIDE 03: Vision Foundations & CNN Backbones (Units I & II)]
*(Speaker 1 advances to Slide 3)*

> "To address this challenge systematically, our pipeline directly implements the core theoretical principles of **Unit I: Foundations of Computer Vision** and **Unit II: Convolutional Neural Networks**.
> 
> In accordance with **Course Outcome CO1**, raw CCTV video frames are standardized to an input tensor $I \in \mathbb{R}^{3 \times 640 \times 640}$ with values normalized between 0.0 and 1.0. We apply **letterbox preprocessing**, which uses uniform scaling and symmetric border padding. This ensures that the true physical aspect ratios of workers are preserved without artificial geometric distortion before tensor feeding.
> 
> Moving to **Unit II and Course Outcome CO2**, our detector extracts multi-scale feature hierarchies through a deep convolutional backbone employing cross-stage partial connections with Batch Normalization and SiLU activations. 
> 
> Crucially, our network outputs predictions across three distinct spatial scales:
> - First, the **P3 Feature Map at Stride 8** with an 80-by-80 grid, which preserves high spatial resolution essential for detecting **small objects** such as safety helmets and gloves.
> - Second, the **P4 Feature Map at Stride 16** with a 40-by-40 grid, capturing medium-scale structures like reflective vests.
> - And third, the **P5 Feature Map at Stride 32** with a 20-by-20 grid, capturing large global receptive fields for full human body localization.
> 
> However, our mathematical analysis of the **theoretical receptive field equation**:
> $$\text{RF}_l = \text{RF}_{l-1} + (k_l - 1) \cdot \prod_{i=1}^{l-1} s_i$$
> reveals why single-stage models struggle at long focal distances. When a worker is 40 meters away, their safety gloves occupy fewer than 10-by-10 pixels. On the P5 stride-32 feature map, this entire glove projects to less than a third of a single convolutional receptive cell, causing high-frequency edge and texture signals to be completely attenuated by strided convolutions.
> 
> To explain how our architecture overcomes these challenges and formulates detection loss, I will now hand over to my teammate, **[Speaker 2's Name]**."

*(Speaker 1 nods and gestures toward Speaker 2)*

---

### SPEAKER 2 (Deep Learning Architect & Training Pipeline)
**Duration:** ~3 Minutes 30 Seconds  
**Slides Covered:** Slide 4, Slide 5, Slide 6  

#### [SLIDE 04: Anchor-Free Decoupled Architecture & Multi-Task Loss (Unit IV)]
*(Speaker 2 steps forward with confidence)*

> "Thank you, **[Speaker 1's Name]**. Good morning, professors and examiners.
> 
> Building on the foundations of **Unit IV: Object Detection and Localization (Course Outcome CO4)**, we implemented an **anchor-free, single-stage detection architecture**.
> 
> Unlike older two-stage architectures such as Faster R-CNN, or older anchor-based detectors which rely on manually tuned anchor priors, our custom PPE-CSPNet v2 model predicts bounding boxes directly at feature grid points. 
> 
> Crucially, we utilize **decoupled detection heads**. In convolutional neural networks, object classification requires spatial translation invariance, whereas bounding box regression requires translation equivariance. Coupling these into a single convolutional head introduces conflicting gradient updates. Our architecture decouples the task into two parallel convolutional branches at each scale: one branch outputs class probability logits for our 6 PPE categories, while the other branch predicts continuous coordinate offsets $(l, t, r, b)$ from grid cell centers.
> 
> To train the network end-to-end, we formulate a joint multi-task loss function:
> $$\mathcal{L}_{\text{total}} = 7.5 \cdot \mathcal{L}_{\text{CIoU}} + 0.5 \cdot \mathcal{L}_{\text{BCE}} + 1.5 \cdot \mathcal{L}_{\text{DFL}}$$
> 
> The core regression driver is the **Complete Intersection over Union (CIoU) loss**:
> $$\mathcal{L}_{\text{CIoU}} = 1 - \text{IoU} + \frac{\rho^2(b, b^{gt})}{c^2} + \alpha v$$
> 
> Unlike standard IoU, CIoU penalizes three geometric factors simultaneously:
> 1. The bounding box overlap shortfall.
> 2. The Euclidean distance $\rho^2$ between predicted and ground-truth centroids normalized by the enclosing diagonal $c$.
> 3. And most importantly, the **aspect ratio penalty term $v$**, defined as:
> $$v = \frac{4}{\pi^2} \left(\arctan\frac{w^{gt}}{h^{gt}} - \arctan\frac{w}{h}\right)^2$$
> 
> This aspect ratio term is mathematically vital for our study because it directly penalizes the model when human aspect ratios undergo geometric distortion under steep camera angles."

---

#### [SLIDE 05: Transfer Learning & Controlled Viewpoint Partitioning (Unit III)]
*(Speaker 2 advances to Slide 5)*

> "Turning to **Unit III: Transfer Learning and Domain Adaptation (Course Outcome CO3)**, training deep single-stage detectors from scratch on limited construction datasets leads to severe overfitting.
> 
> We initialized our network using pretrained COCO weights (`yolov8n.pt`, 3.2 million parameters), transferring generalized edge, texture, and contour extractors. We then fine-tuned the model for 50 epochs using the AdamW optimizer with cosine annealing learning rate scheduling from $10^{-3}$ to $10^{-2}$.
> 
> To rigorously isolate the **viewpoint generalization gap**, we partitioned our evaluation into four distinct geometric test splits representing increasing levels of **covariate shift**:
> - **Split A — Frontal CCTV (In-Distribution Baseline):** 0 to 15 degree elevation, 5 to 10 meters distance.
> - **Split B — Side / High-Corner Angled:** 45 to 60 degree elevation, 10 to 20 meters distance.
> - **Split C — Overhead Top-Down:** 65 to 85 degree steep elevation, 6 to 15 meters height.
> - **Split D — Far-Distance Scale Shift:** 30 to 50 meters standoff range.
> 
> In machine learning theory, covariate shift occurs when the input distribution $P(X)$ changes between training and testing while the conditional distribution $P(Y \mid X)$ remains unchanged. As camera pitch exceeds 60 degrees, vertical foreshortening alters the visual distribution of workers so severely that standard models fail completely."

---

#### [SLIDE 06: Spatial Compliance & Multi-Item Association Engine]
*(Speaker 2 advances to Slide 6)*

> "Once raw bounding boxes are predicted, raw detections must be converted into actionable safety audits. Under **Unit IV post-processing**, we pass raw predictions through **Non-Maximum Suppression (NMS)** with a confidence threshold $\tau_c = 0.35$ and an IoU threshold $\tau_{\text{IoU}} = 0.45$.
> 
> To audit individual workers, we developed a hierarchical **Spatial Compliance Association Engine**:
> 1. Every detected worker establishes a root anchor box $B_{\text{person}}$.
> 2. We extract the worker's **Head Zone** (the top 0% to 30% of the bounding box). If an uncovered head is detected, the engine flags `ALERT: NO_HELMET`.
> 3. We evaluate the **Torso Zone** (25% to 68% height), calibrated to 70% of the worker's torso width. If reflective vest striping is missing, it triggers `ALERT: NO_VEST`.
> 4. We evaluate the **Hands Zone** (60% to 95% height), utilizing a compact 28% width window to detect high-visibility safety gloves or trigger `ALERT: NO_GLOVES`.
> 
> Furthermore, during real-world webcam testing, we encountered a classic industrial false-alarm problem: tall wooden wardrobe panels and door frames exhibited vertical aspect ratios similar to standing humans, triggering false missing vest alarms. 
> 
> We solved this by engineering an **Architectural Boundary Filter**: any vertical structure extending from the upper 6% to the bottom 82% of the frame along room perimeters is automatically classified as stationary furniture and rejected.
> 
> I will now hand over to **[Speaker 3's Name]**, who will reveal our empirical benchmark findings, lead our live system demonstration, and present our ESP32 IoT integration."

*(Speaker 2 nods and passes the floor to Speaker 3)*

---

### SPEAKER 3 (Benchmark Lead, Live System Demo & Cyber-Physical IoT)
**Duration:** ~4 Minutes 30 Seconds  
**Slides Covered:** Slide 7, Slide 8, [LIVE DEMO SHOWCASE], Slide 9, Slide 10  

#### [SLIDE 07: Empirical Benchmark: Cross-Viewpoint mAP Drop Report (Unit VI)]
*(Speaker 3 steps forward with energy)*

> "Thank you, **[Speaker 2's Name]**. Good morning, professors and examiners.
> 
> Turning to **Unit VI: Interpretability Techniques and Error Analysis (Course Outcome CO6)**, Slide 7 presents the headline empirical discovery of our project.
> 
> When evaluated on our In-Distribution Frontal CCTV baseline, our single-stage detector achieves an outstanding **90.0% mAP@50**.
> 
> However, when the exact same model is evaluated on Overhead Ceiling-Mounted CCTV at 75 degrees pitch, performance plummets to **46.2% mAP@50**. That represents a staggering **-48.8% relative mAP degradation**! Under Far-Distance CCTV at 40 meters, performance drops to 0.0% due to sub-pixel attenuation.
> 
> Why does this catastrophic degradation occur? Our Unit VI failure analysis identified three primary computer vision failure modes:
> 1. **Aspect Ratio Inversion:** A human body in frontal view has an aspect ratio of roughly 1-to-2.8. In an overhead view, the body foreshortens into a roughly circular 1-to-1 projection.
> 2. **Severe Self-Occlusion:** From 75 degrees above, the hardhat brim occludes more than 70% of the safety vest beneath it, causing the model to incorrectly flag compliant workers as missing vests.
> 3. **Sub-Pixel Glove Loss:** Hands and gloves are occluded by worker torsos and toolboxes."

---

#### [SLIDE 08: System Engineering & High-Performance UI (60 FPS)]
*(Speaker 3 advances to Slide 8)*

> "To deploy this model into production, we engineered a high-performance, real-time surveillance platform that strictly fulfills **Curriculum Practical 7**.
> 
> Standard Python computer vision applications suffer severe video lag: performing PyTorch inference (~35 milliseconds per frame) inside the video capture loop drops playback to a stuttering 15 FPS.
> 
> We resolved this through three engineering breakthroughs:
> 1. **`AsyncPPEInferenceWorker`:** We decoupled video capture, model inference, and UI rendering into independent asynchronous background threads with thread-safe double buffers.
> 2. **TurboJPEG Byte Streaming:** Instead of streaming raw 1.2 MB frame tensors, we compress video into optimized JPEG byte payloads (~20 KB), achieving a **40-fold bandwidth reduction**.
> 3. **DOM Throttling:** We throttle SVG bounding box event updates to 4 Hz, allowing the video feed to run at a buttery-smooth **60 frames per second** with zero UI freezing.
> 
> Let us now transition to our **Live System Demonstration**."

---

#### [LIVE SYSTEM DEMONSTRATION SHOWCASE (~1.5 Minutes)]
*(Speaker 3 transitions to the laptop screen or live browser window showing the active dashboard at `http://localhost:8501`)*

> *(Speaker 3 points to the screen)*:
> "As you can see on our live dashboard running at `localhost:8501`:
> 
> 1. **Dual CCTV Side-by-Side Comparison:**  
>    On the left pane, we have our **Frontal CCTV feed** (running live from our laptop webcam). On the right pane, we have our simulated **Overhead High-Angle CCTV feed**.
> 
> 2. **Real-Time Worker Compliance Audit:**  
>    Notice as I stand before the camera, the system detects my person box with high confidence. Because I am currently wearing normal civilian clothes without a hardhat or safety vest, the engine immediately flags:
>    - `ALERT: NO_HELMET` localized precisely to my head region.
>    - `ALERT: NO_VEST` localized to my torso.
> 
> 3. **Compact Anatomical Bounding Boxes:**  
>    Notice that the bounding boxes are tightly calibrated—the head box is exactly 46% width, and the vest box is 70% width, eliminating overlapping clutter.
> 
> 4. **Glove Detection:**  
>    When I raise my hands, our localized hand-zone color filter analyzes my hands. Since I am bare-handed, it triggers `ALERT: NO_GLOVES`. If high-visibility safety gloves are worn, it immediately shifts to a green compliance status.
> 
> 5. **Architectural Filter in Action:**  
>    Notice that the wooden cupboard in the background—which earlier triggered false person alarms—is now 100% ignored by our architectural boundary filter. Only the real human is tracked.
> 
> 6. **Live Telemetry & Telemetry HUD:**  
>    At the bottom, our live HUD displays our active worker count, active safety hazards, and our real-time empirical mAP degradation metric of **-48.8%**."

*(Speaker 3 transitions back to the slide deck for Slide 9)*

---

#### [SLIDE 09: Cyber-Physical Integration: ESP32 IoT Smart Helmet Matrix]
*(Speaker 3 advances to Slide 9)*

> "To make our safety system truly fail-safe, we integrated computer vision with edge hardware: the **ESP32 IoT Smart Hardhat Matrix**.
> 
> Even the best computer vision models can experience blind spots when workers walk behind scaffolding or under dark tunnels. We embedded an ESP32 dual-core microcontroller directly inside the worker's hardhat.
> 
> The helmet is equipped with three critical edge sensors:
> 1. An **MPU6050 6-Axis Accelerometer and Gyroscope**, which samples at 50 Hz to detect high-impact falls or head trauma exceeding a 4.5G threshold.
> 2. A **DHT22 Temperature and Humidity Sensor**, which monitors heat exhaustion in extreme outdoor environments.
> 3. An **MQ-7 Toxic Gas Sensor**, which detects lethal Carbon Monoxide leaks in confined spaces.
> 
> The helmet transmits telemetry packets via Wi-Fi to our central surveillance backend at 10 Hz. If an emergency occurs or an impact is detected, the on-helmet buzzer sounds instantly (<15ms latency), and an automated dispatch alarm is sent to site emergency response."

---

#### [SLIDE 10: Conclusion, Future Roadmap & Viva Voce Defense]
*(Speaker 3 advances to Slide 10)*

> "To conclude our presentation:
> 
> In this capstone project, our group has:
> 1. Scientifically quantified the **-48.8% viewpoint generalization gap** of single-stage detectors when moving from frontal to overhead industrial camera perspectives.
> 2. Mastered and implemented all major course modules—from Unit I image preprocessing and Unit II CNN backbones, to Unit IV CIoU anchor-free loss and Unit VI error analysis.
> 3. Built a high-performance **60 FPS multi-threaded real-time surveillance platform** with TurboJPEG streaming and architectural false-alarm suppression.
> 4. And demonstrated hardware-software synergy through our **ESP32 IoT Smart Helmet Matrix**.
> 
> For our future roadmap, we propose adding **homographic 3D perspective data augmentation** to model training, adding a **high-resolution P2 stride-4 feature head** for small distant PPE, and implementing **multi-camera 3D epipolar fusion**.
> 
> On behalf of our entire group—**[Speaker 1]**, **[Speaker 2]**, and **[Speaker 3]**—we thank the respected faculty and examiners for your time and guidance.
> 
> We are now ready for your Viva Voce questions."

*(All 3 group members stand attentively, ready for Q&A)*

---

## High-Probability Viva Voce Defense Cheat Sheet

### Question 1 (For Speaker 1 / Unit I & II):
**Examiner:** *"Why did you use letterbox preprocessing instead of simply resizing the image to $640 \times 640$ directly?"*  
**Model Answer (Speaker 1):**  
*"Sir/Ma'am, direct resizing via standard interpolation non-uniformly stretches the image if the raw camera aspect ratio is 16:9 or 4:3. That would artificially squash or elongate worker proportions, distorting the natural width-to-height ratio. Letterbox resizing preserves the original aspect ratio by scaling uniformly and padding the borders symmetrically with neutral gray, ensuring the CNN learns true physical human geometry (Course Outcome CO1)."*

---

### Question 2 (For Speaker 2 / Unit IV):
**Examiner:** *"Why did you choose CIoU loss over standard IoU or GIoU loss for bounding box regression?"*  
**Model Answer (Speaker 2):**  
*"Standard IoU has zero gradient when predicted and ground truth boxes do not overlap. Generalized IoU (GIoU) adds an enclosing area penalty, but still struggles when boxes have identical areas or aspect ratios. Complete IoU (CIoU) adds two crucial terms: normalized central point Euclidean distance $\frac{\rho^2}{c^2}$, and an aspect ratio consistency penalty $v = \frac{4}{\pi^2}(\arctan\frac{w^{gt}}{h^{gt}} - \arctan\frac{w}{h})^2$. In our viewpoint study, aspect ratio collapse is the dominant failure mode, making CIoU mathematically superior (Course Outcome CO4)."*

---

### Question 3 (For Speaker 3 / Unit VI):
**Examiner:** *"Why does the model drop by -48.8% under overhead CCTV? Is it the model's fault or the dataset's fault?"*  
**Model Answer (Speaker 3):**  
*"It is fundamentally a covariate shift between the training data distribution and the deployment domain (Unit III & VI). Public training datasets feature frontal eye-level workers where human aspect ratio is $1:2.8$ and the vest is fully visible. From overhead cameras at 75 degrees, orthographic foreshortening collapses the aspect ratio to $1:1$ and the hardhat brim occludes over 70% of the reflective vest. The single-stage model's learned spatial inductive bias is broken by this perspective shift."*

---

### Question 4 (For Speaker 2 / Unit IV & Engineering):
**Examiner:** *"How did you prevent the wooden cupboard in the background from being detected as a worker with missing PPE?"*  
**Model Answer (Speaker 2):**  
*"We implemented an Architectural Boundary Filter in `src/compliance_engine.py`. Tall stationary furniture panels share the vertical aspect ratio of standing humans, causing CNN feature maps to trigger false person activations. We engineered boundary constraints: any vertical structure extending from the upper 6% to the bottom 82% of the frame along room margins is identified as static room architecture and rejected, ensuring only actual human workers are audited."*

---

### Question 5 (For Speaker 3 / Systems & Practical 7):
**Examiner:** *"How did you achieve 60 FPS video playback when deep learning inference takes ~35ms per frame?"*  
**Model Answer (Speaker 3):**  
*"If video capture and inference run in a single thread, $35\text{ms} + 15\text{ms}$ rendering caps performance at $\sim 20$ FPS. We decoupled capture and inference into a dedicated background worker `AsyncPPEInferenceWorker` using thread-safe double buffers. Video rendering runs asynchronously at 60 FPS, while inference results update the buffer in the background, and DOM bounding box updates are throttled to 4 Hz."*

---

### Question 6 (For Speaker 1 / Unit II):
**Examiner:** *"Why does glove detection fail completely at 40 meters distance?"*  
**Model Answer (Speaker 1):**  
*"At 40 meters, a safety glove spans fewer than $10 \times 10$ pixels. In our CNN backbone, the deepest feature level P5 operates at stride 32. Mathematically, a $10 \times 10$ object spans less than $0.31$ grid cells on P5. Through successive strided pooling and convolutions, the high-frequency color and edge gradients of the glove are completely attenuated, exceeding the theoretical receptive field resolving limit of the network."*

---
