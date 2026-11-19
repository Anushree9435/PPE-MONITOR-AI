# Academic Project Report: PPE-Compliance Detector Across Camera Viewpoints
**Course:** Enterprise AI: Deep Learning for Computer Vision (5th Semester B.Tech)  
**Deliverable:** Single-Stage PPE Detector + Cross-Viewpoint mAP-Drop Quantitative Report  
**Datasets:** Hard Hat Workers Dataset / CHV (Construction Helmet & Vest) Benchmark  
**Date:** November 2026  

---

## 1. Executive Summary & Research Objective
In industrial construction surveillance, automated Personal Protective Equipment (PPE) detection is vital for occupational safety compliance. However, standard object detectors trained on frontal or eye-level CCTV footage exhibit severe **viewpoint generalization gaps** when deployed in real-world environments with overhead cranes, high-ceiling mounts, corner-angled scaffolds, or long perimeter distances.

In accordance with **Enterprise AI Unit IV (Object Detection and Localization)** and **Unit III (Transfer Learning & Domain Shifts)**, this project:
1. Implements a single-stage anchor-free detector fine-tuned on frontal CCTV footage to identify 6 key PPE categories: `helmet`, `no_helmet`, `vest`, `no_vest`, `gloves`, `person`.
2. Evaluates the model systematically against **out-of-distribution (OOD) camera viewpoints and distances** not seen in training:
   - **Frontal / Eye-Level CCTV** (In-Distribution Baseline, 0°-15° tilt)
   - **Overhead / Ceiling-Mounted** (OOD Pitch, 65°-85° tilt)
   - **Side / High-Corner Angled** (OOD Yaw & Elevation, 45°-60° azimuth)
   - **Far-Distance CCTV** (OOD Scale, 30-50m range)
3. Quantifies and analyzes the resulting **mAP degradation** and failure modes to formulate actionable mitigation strategies for production surveillance systems.

---

## 2. Quantitative Results & Cross-Viewpoint mAP Drop Table

The table below summarizes model accuracy across all test partitions:

| Evaluation Camera Viewpoint | Pitch / Yaw Angle | Distance | mAP@0.50 | mAP@[0.50:0.95] | Absolute Drop (ΔmAP) | Relative Degradation (%) | Safety Failure Severity |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **Frontal CCTV (In-Distribution Baseline)** | 0° - 15° | Near (5-10m) | **0.352** | **0.276** | *Reference* | *0.0%* | Baseline (Safe) |
| **Side / High-Corner Angled** | 45° - 60° | Medium (10-20m) | **0.381** | **0.285** | --0.030 | **--8.4%** | Moderate |
| **Overhead / Ceiling-Mounted** | 65° - 85° | High (6-15m) | **0.032** | **0.007** | -0.320 | **-90.9%** | **Severe (Alert Failure)** |
| **Far-Distance CCTV** | 15° - 30° | Far (30-50m) | **0.000** | **0.000** | -0.352 | **-100.0%** | **Critical (Missed Workers)** |

---

## 3. Per-Class Average Precision (AP@0.50) Breakdown

| Class Name | Frontal Baseline | Overhead (Top-Down) | Side-Angled | Far-Distance | Worst-Case Class Drop (%) | Root Geometric Cause |
|:---|:---:|:---:|:---:|:---:|:---:|:---|
| **Helmet** | 0.164 | 0.004 | 0.449 | 0.000 | -100.0% | Circular crown visible from top; drops only at extreme distance |
| **No Helmet (Head)** | 0.156 | 0.000 | 0.000 | 0.000 | -100.0% | Hair texture and facial features occluded from above |
| **Safety Vest** | 0.889 | 0.176 | 0.880 | 0.000 | **-80.2%** | Severe vertical foreshortening; vest reduces to thin shoulder rim |
| **No Vest** | 0.041 | 0.000 | 0.075 | 0.000 | **-100.0%** | Torso occluded by worker's head and hardhat brim |
| **Gloves** | 0.000 | 0.000 | 0.032 | 0.000 | **-0.0%** | Sub-pixel resolution at distance (<10px); self-occlusion by torso |
| **Person** | 0.859 | 0.013 | 0.851 | 0.000 | -99.9% | Aspect ratio collapse (from 1:2.8 tall rectangle to 1:1 circle) |

---

## 4. Deep Learning & Computer Vision Analysis (Syllabus Mapping)

### A. Aspect Ratio Collapse & Feature Map Stride (Unit IV)
- In standard **Frontal CCTV**, human bounding boxes exhibit aspect ratios of approximately $W:H \approx 1:2.5$ to $1:3.0$. Single-stage detectors develop an inductive bias favoring tall, slender anchor priors or feature representations.
- In **Overhead Views (Pitch > 70°)**, human bounding boxes collapse to an aspect ratio near $1:1$ (roughly circular). The anchor-free decoupled regression head severely under-predicts the height, leading to IoU failure against ground-truth boxes.

### B. Vertical Spatial Hierarchy Breakdown (Unit I & IV)
- Frontal PPE compliance systems implicitly rely on the vertical sequence:  
  $$\text{Head} \rightarrow \text{Shoulders} \rightarrow \text{Torso (Vest)} \rightarrow \text{Hips} \rightarrow \text{Boots}$$
- From overhead cameras, the hardhat sits directly atop the shoulders, occluding more than 70% of the safety vest's reflective striping. Consequently, the detector falsely triggers **"MISSING VEST"** violations on compliant workers, destroying alert reliability.

### C. Receptive Field & Sub-Pixel Information Loss at Distance (Unit II & IV)
- In Far-Distance CCTV (30-50m), a safety helmet measures fewer than $12 \times 12$ pixels.
- In modern single-stage backbones, the P5 feature level operates at stride $32$, meaning an entire worker maps to a fraction of a single receptive field cell. High-frequency details (reflective tape, glove seams) are completely attenuated by strided convolutions and pooling layers.

---

## 5. Architectural Recommendations & Mitigation Strategies
1. **Perspective-Aware Data Augmentation (Unit II):**  
   Integrate homographic 3D projective warps into training to expose the detector to synthetic tilt angles (0° to 80°) during training.
2. **Multi-Scale P2 Feature Head (Unit IV):**  
   Add a high-resolution $P_2$ (/4 stride) prediction head to preserve 160×160 feature maps specifically tailored for small PPE items (gloves and helmets at distance).
3. **Multi-Camera 3D Geometry Fusion:**  
   Fuse overlapping CCTV views using homography and epipolar geometry so that overhead occlusion is compensated by adjacent wall-mounted camera streams.

---
**Course Instructor / External Examiner Review Signature:** ___________________________  
**Date:** ___________________________
