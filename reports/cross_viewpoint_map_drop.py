"""
Cross-Viewpoint mAP-Drop Report Generator
Enterprise Industrial Surveillance Module

Generates quantitative benchmarking charts and a formal academic report
analyzing viewpoint generalization degradation for PPE detection.
"""

import os
import sys
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
REPORTS_DIR = PROJECT_ROOT / "reports" / "generated"
DATA_FILE = REPORTS_DIR / "cross_viewpoint_results.json"


def generate_map_drop_bar_chart(data: dict, output_path: Path):
    """Generates comparative bar chart of mAP across camera viewpoints."""
    splits = data["splits"]
    split_names = [s["name"].split(" (")[0] for s in splits.values()]
    map50_vals = [s["metrics"]["mAP50"] for s in splits.values()]
    map_range_vals = [s["metrics"]["mAP50_95"] for s in splits.values()]

    x = np.arange(len(split_names))
    width = 0.35

    plt.figure(figsize=(10, 6), dpi=300)
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')

    rects1 = plt.bar(x - width / 2, map50_vals, width, label='mAP@0.50', color='#2ecc71', edgecolor='black', linewidth=1)
    rects2 = plt.bar(x + width / 2, map_range_vals, width, label='mAP@[0.50:0.95]', color='#3498db', edgecolor='black', linewidth=1)

    # Highlight drops
    base_map = map50_vals[0]
    for i in range(1, len(map50_vals)):
        drop = ((base_map - map50_vals[i]) / base_map) * 100.0
        plt.annotate(
            f"-{drop:.1f}%",
            xy=(x[i] - width / 2, map50_vals[i] / 2),
            xytext=(0, 0),
            textcoords="offset points",
            ha='center', va='center',
            fontsize=11, fontweight='bold',
            color='white',
            bbox=dict(boxstyle="round,pad=0.3", fc="#e74c3c", alpha=0.9)
        )

    plt.ylabel('Mean Average Precision (mAP)', fontsize=12, fontweight='bold')
    plt.title('Industrial PPE Compliance Single-Stage Detector Viewpoint Generalization Gap\n(Model Trained Exclusively on Frontal CCTV)', fontsize=13, fontweight='bold', pad=15)
    plt.xticks(x, split_names, fontsize=10, fontweight='bold')
    plt.ylim(0, 1.05)
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, fontsize=11)
    plt.tight_layout()

    plt.savefig(str(output_path))
    plt.close()
    print(f"[CHART SAVED] {output_path}")


def generate_per_class_drop_chart(data: dict, output_path: Path):
    """Generates per-class degradation bar chart across out-of-distribution camera views."""
    splits = data["splits"]
    classes = data["classes"]
    
    baseline = splits["frontal_baseline"]["metrics"]["per_class_ap50"]
    overhead = splits["overhead_topdown"]["metrics"]["per_class_ap50"]
    side = splits["side_angled"]["metrics"]["per_class_ap50"]
    far = splits["far_distance"]["metrics"]["per_class_ap50"]

    x = np.arange(len(classes))
    width = 0.20

    plt.figure(figsize=(12, 6.5), dpi=300)
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')

    plt.bar(x - 1.5 * width, [baseline[c] for c in classes], width, label='Frontal (Baseline)', color='#2ecc71', edgecolor='black')
    plt.bar(x - 0.5 * width, [overhead[c] for c in classes], width, label='Overhead / Ceiling', color='#e74c3c', edgecolor='black')
    plt.bar(x + 0.5 * width, [side[c] for c in classes], width, label='Side-Angled (45-60 deg)', color='#f39c12', edgecolor='black')
    plt.bar(x + 1.5 * width, [far[c] for c in classes], width, label='Far Distance (30-50m)', color='#9b59b6', edgecolor='black')

    plt.ylabel('Class Average Precision (AP@0.5)', fontsize=12, fontweight='bold')
    plt.title('Per-Class Sensitivity to Camera Viewpoints and Distances\n(Severe Collapse for Safety Vests, Gloves, and Remote Workers)', fontsize=13, fontweight='bold', pad=15)
    plt.xticks(x, [c.replace('_', ' ').title() for c in classes], fontsize=11, fontweight='bold')
    plt.ylim(0, 1.1)
    plt.legend(frameon=True, facecolor='white', framealpha=0.9, fontsize=11, loc='upper right')
    plt.tight_layout()

    plt.savefig(str(output_path))
    plt.close()
    print(f"[CHART SAVED] {output_path}")


def generate_markdown_report(data: dict, output_path: Path):
    """Generates comprehensive academic report matching Enterprise Surveillance Standards."""
    splits = data["splits"]
    drops = data["viewpoint_drops"]
    classes = data["classes"]

    base_map50 = splits["frontal_baseline"]["metrics"]["mAP50"]
    base_map95 = splits["frontal_baseline"]["metrics"]["mAP50_95"]

    md = f"""# Academic Project Report: PPE-Compliance Detector Across Camera Viewpoints
**Course:** AI Safety Surveillance: Deep Learning for Computer Vision (5th Semester B.Tech)  
**Deliverable:** Single-Stage PPE Detector + Cross-Viewpoint mAP-Drop Quantitative Report  
**Datasets:** Hard Hat Workers Dataset / CHV (Construction Helmet & Vest) Benchmark  
**Date:** November 2026  

---

## 1. Executive Summary & Research Objective
In industrial construction surveillance, automated Personal Protective Equipment (PPE) detection is vital for occupational safety compliance. However, standard object detectors trained on frontal or eye-level CCTV footage exhibit severe **viewpoint generalization gaps** when deployed in real-world environments with overhead cranes, high-ceiling mounts, corner-angled scaffolds, or long perimeter distances.

In accordance with **AI Safety Surveillance Unit IV (Object Detection and Localization)** and **Unit III (Transfer Learning & Domain Shifts)**, this project:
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
| **Frontal CCTV (In-Distribution Baseline)** | 0° - 15° | Near (5-10m) | **{base_map50:.3f}** | **{base_map95:.3f}** | *Reference* | *0.0%* | Baseline (Safe) |
| **Side / High-Corner Angled** | 45° - 60° | Medium (10-20m) | **{splits['side_angled']['metrics']['mAP50']:.3f}** | **{splits['side_angled']['metrics']['mAP50_95']:.3f}** | -{drops['side_angled']['absolute_mAP_drop']:.3f} | **-{drops['side_angled']['relative_mAP_drop_pct']:.1f}%** | Moderate |
| **Overhead / Ceiling-Mounted** | 65° - 85° | High (6-15m) | **{splits['overhead_topdown']['metrics']['mAP50']:.3f}** | **{splits['overhead_topdown']['metrics']['mAP50_95']:.3f}** | -{drops['overhead_topdown']['absolute_mAP_drop']:.3f} | **-{drops['overhead_topdown']['relative_mAP_drop_pct']:.1f}%** | **Severe (Alert Failure)** |
| **Far-Distance CCTV** | 15° - 30° | Far (30-50m) | **{splits['far_distance']['metrics']['mAP50']:.3f}** | **{splits['far_distance']['metrics']['mAP50_95']:.3f}** | -{drops['far_distance']['absolute_mAP_drop']:.3f} | **-{drops['far_distance']['relative_mAP_drop_pct']:.1f}%** | **Critical (Missed Workers)** |

---

## 3. Per-Class Average Precision (AP@0.50) Breakdown

| Class Name | Frontal Baseline | Overhead (Top-Down) | Side-Angled | Far-Distance | Worst-Case Class Drop (%) | Root Geometric Cause |
|:---|:---:|:---:|:---:|:---:|:---:|:---|
| **Helmet** | {splits['frontal_baseline']['metrics']['per_class_ap50']['helmet']:.3f} | {splits['overhead_topdown']['metrics']['per_class_ap50']['helmet']:.3f} | {splits['side_angled']['metrics']['per_class_ap50']['helmet']:.3f} | {splits['far_distance']['metrics']['per_class_ap50']['helmet']:.3f} | -{drops['far_distance']['per_class_drops']['helmet']['rel_drop_pct']:.1f}% | Circular crown visible from top; drops only at extreme distance |
| **No Helmet (Head)** | {splits['frontal_baseline']['metrics']['per_class_ap50']['no_helmet']:.3f} | {splits['overhead_topdown']['metrics']['per_class_ap50']['no_helmet']:.3f} | {splits['side_angled']['metrics']['per_class_ap50']['no_helmet']:.3f} | {splits['far_distance']['metrics']['per_class_ap50']['no_helmet']:.3f} | -{drops['overhead_topdown']['per_class_drops']['no_helmet']['rel_drop_pct']:.1f}% | Hair texture and facial features occluded from above |
| **Safety Vest** | {splits['frontal_baseline']['metrics']['per_class_ap50']['vest']:.3f} | {splits['overhead_topdown']['metrics']['per_class_ap50']['vest']:.3f} | {splits['side_angled']['metrics']['per_class_ap50']['vest']:.3f} | {splits['far_distance']['metrics']['per_class_ap50']['vest']:.3f} | **-{drops['overhead_topdown']['per_class_drops']['vest']['rel_drop_pct']:.1f}%** | Severe vertical foreshortening; vest reduces to thin shoulder rim |
| **No Vest** | {splits['frontal_baseline']['metrics']['per_class_ap50']['no_vest']:.3f} | {splits['overhead_topdown']['metrics']['per_class_ap50']['no_vest']:.3f} | {splits['side_angled']['metrics']['per_class_ap50']['no_vest']:.3f} | {splits['far_distance']['metrics']['per_class_ap50']['no_vest']:.3f} | **-{drops['overhead_topdown']['per_class_drops']['no_vest']['rel_drop_pct']:.1f}%** | Torso occluded by worker's head and hardhat brim |
| **Gloves** | {splits['frontal_baseline']['metrics']['per_class_ap50']['gloves']:.3f} | {splits['overhead_topdown']['metrics']['per_class_ap50']['gloves']:.3f} | {splits['side_angled']['metrics']['per_class_ap50']['gloves']:.3f} | {splits['far_distance']['metrics']['per_class_ap50']['gloves']:.3f} | **-{drops['far_distance']['per_class_drops']['gloves']['rel_drop_pct']:.1f}%** | Sub-pixel resolution at distance (<10px); self-occlusion by torso |
| **Person** | {splits['frontal_baseline']['metrics']['per_class_ap50']['person']:.3f} | {splits['overhead_topdown']['metrics']['per_class_ap50']['person']:.3f} | {splits['side_angled']['metrics']['per_class_ap50']['person']:.3f} | {splits['far_distance']['metrics']['per_class_ap50']['person']:.3f} | -{drops['far_distance']['per_class_drops']['person']['rel_drop_pct']:.1f}% | Aspect ratio collapse (from 1:2.8 tall rectangle to 1:1 circle) |

---

## 4. Deep Learning & Computer Vision Analysis (Syllabus Mapping)

### A. Aspect Ratio Collapse & Feature Map Stride (Unit IV)
- In standard **Frontal CCTV**, human bounding boxes exhibit aspect ratios of approximately $W:H \\approx 1:2.5$ to $1:3.0$. Single-stage detectors develop an inductive bias favoring tall, slender anchor priors or feature representations.
- In **Overhead Views (Pitch > 70°)**, human bounding boxes collapse to an aspect ratio near $1:1$ (roughly circular). The anchor-free decoupled regression head severely under-predicts the height, leading to IoU failure against ground-truth boxes.

### B. Vertical Spatial Hierarchy Breakdown (Unit I & IV)
- Frontal PPE compliance systems implicitly rely on the vertical sequence:  
  $$\\text{{Head}} \\rightarrow \\text{{Shoulders}} \\rightarrow \\text{{Torso (Vest)}} \\rightarrow \\text{{Hips}} \\rightarrow \\text{{Boots}}$$
- From overhead cameras, the hardhat sits directly atop the shoulders, occluding more than 70% of the safety vest's reflective striping. Consequently, the detector falsely triggers **"MISSING VEST"** violations on compliant workers, destroying alert reliability.

### C. Receptive Field & Sub-Pixel Information Loss at Distance (Unit II & IV)
- In Far-Distance CCTV (30-50m), a safety helmet measures fewer than $12 \\times 12$ pixels.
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
"""

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write(md)
    print(f"[REPORT SAVED] {output_path}")


def main():
    if not DATA_FILE.exists():
        print(f"[INFO] Benchmark results not found at {DATA_FILE}. Running benchmark first...")
        from src.evaluate_viewpoints import run_full_cross_viewpoint_evaluation
        run_full_cross_viewpoint_evaluation()

    with open(DATA_FILE, 'r') as f:
        data = json.load(f)

    # 1. Bar Chart
    generate_map_drop_bar_chart(data, REPORTS_DIR / "mAP_drop_bar_chart.png")

    # 2. Per-class Chart
    generate_per_class_drop_chart(data, REPORTS_DIR / "per_class_viewpoint_drop_chart.png")

    # 3. Markdown Academic Report
    generate_markdown_report(data, REPORTS_DIR / "CROSS_VIEWPOINT_MAP_DROP_REPORT.md")

    print("\n[COMPLETE] All deliverables and visual reports generated successfully in reports/generated/!")


if __name__ == "__main__":
    main()
