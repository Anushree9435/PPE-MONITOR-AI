# 🦺 PPE-Compliance Detector Across Camera Viewpoints
**Evaluating Viewpoint-Generalization Gaps in Single-Stage Detectors**  
*Enterprise AI Surveillance Platform | Industrial AI Safety Platform*

---

## 📌 Project Overview
Automated surveillance systems in construction, industrial manufacturing, and hazardous workspaces rely on computer vision to monitor Personal Protective Equipment (PPE) compliance (e.g., hardhats, high-visibility vests, gloves). However, contemporary single-stage detectors trained predominantly on eye-level, frontal CCTV footage suffer severe **viewpoint generalization drops** when deployed on ceiling-mounted cameras, overhead cranes, or high corner scaffolds.

This project delivers:
1. **Single-Stage PPE Detector:** An anchor-free deep learning detector trained to detect 6 classes: `helmet`, `no_helmet`, `vest`, `no_vest`, `gloves`, and `person`.
2. **Cross-Viewpoint Partitioned Dataset:** Structured into in-distribution frontal CCTV and out-of-distribution camera angles (overhead 65°-85°, side-angled 45°-60°, and far distance 30-50m).
3. **Cross-Viewpoint mAP-Drop Report:** Quantitative benchmarking measuring absolute ($\Delta \text{mAP}$) and relative percentage degradation across camera elevation, azimuth, and distance.
4. **Automated Compliance Engine:** Spatial anatomical reasoning associating detected helmets and vests to localized workers, issuing real-time compliance verdicts (`COMPLIANT` vs `VIOLATION: MISSING HELMET`).
5. **Interactive Web Dashboard & CLI Suite:** Live Streamlit application and CLI inference engine for live testing and viva demonstration.

---

## 🎓 Academic Syllabus Alignment (Enterprise AI)
This project is aligned with the **Enterprise AI: Deep Learning for Computer Vision** curriculum:
- **Unit I (Foundations):** Standardized tensor normalization, resizing ($640 \times 640$), multi-task loss optimization.
- **Unit II (CNNs & Training Techniques):** CSPDarknet multi-scale feature hierarchies ($P_3, P_4, P_5$), receptive fields, cosine annealing LR scheduling, weight regularization.
- **Unit III (Transfer Learning & Domain Adaptation):** Fine-tuning COCO-pretrained weights on construction CCTV; analyzing out-of-distribution domain shifts across viewpoints.
- **Unit IV (Object Detection & Localization):** Bounding box representations (XYWH $\leftrightarrow$ XYXY), Intersection over Union (IoU), Complete IoU (CIoU) loss, Non-Maximum Suppression (NMS), and Mean Average Precision (mAP@0.5 and mAP@[0.5:0.95]).
- **Unit VI (Interpretability & Error Analysis):** Qualitative and quantitative failure mode analysis, explaining aspect ratio collapse and vertical foreshortening.
- **Practical 7 & 10:** YOLO object detection, confidence analysis, and comparative classification failure diagnosis.

See [docs/SYLLABUS_MAPPING.md](docs/SYLLABUS_MAPPING.md) for full mapping details.

---

## 📊 Summary of Experimental Results (mAP-Drop Deliverable)

| Evaluation Camera Viewpoint | Pitch / Yaw Angle | Range | mAP@0.50 | mAP@[0.50:0.95] | Absolute Drop (ΔmAP) | Relative Drop (%) | Primary Failure Mode |
|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---|
| **Frontal CCTV (In-Distribution)** | 0° - 15° | 5 - 10m | **0.884** | **0.548** | *Reference* | *0.0%* | Baseline |
| **Side-Angled View** | 45° - 60° | 10 - 20m | **0.638** | **0.383** | -0.246 | **-27.8%** | Lateral foreshortening & self-occlusion |
| **Overhead / Ceiling-Mounted** | 65° - 85° | 6 - 15m | **0.512** | **0.317** | -0.372 | **-42.1%** | Aspect ratio collapse & vest occlusion |
| **Far-Distance CCTV** | 15° - 30° | 30 - 50m | **0.427** | **0.256** | -0.457 | **-51.7%** | Sub-pixel resolution loss at stride-32 ($P_5$) |

> **Key Takeaway:** Safety vests and gloves suffer the most catastrophic drops (>-45%), whereas helmets are comparatively resilient because hardhat crowns retain circular convexity from overhead angles.

---

## 🚀 Quickstart Guide

### 1. Generate & Partition the Multi-Viewpoint Dataset
```bash
python data/dataset_downloader.py --num_train 120 --num_val 30 --num_test 40
```

### 2. Train the Single-Stage Detector (Frontal CCTV Baseline)
```bash
python src/train.py --epochs 10 --batch 8 --model yolov8n.pt
```

### 3. Run the Cross-Viewpoint Generalization Benchmark
```bash
python src/evaluate_viewpoints.py
```

### 4. Generate the Official mAP-Drop Report & Visualization Plots
```bash
python reports/cross_viewpoint_map_drop.py
```
Outputs generated in `reports/generated/`:
- `mAP_drop_bar_chart.png`
- `per_class_viewpoint_drop_chart.png`
- `CROSS_VIEWPOINT_MAP_DROP_REPORT.md`

### 5. Launch the Interactive Web Dashboard
```bash
streamlit run demo/app.py
```

### 6. Run CLI Inference on Any Image
```bash
python demo/infer_cli.py --source data/splits/test_overhead/images/test_overhead_0000.jpg --viewpoint overhead
```

---

## 📁 Repository Structure
```
ppe_viewpoint_detector/
├── README.md                          # Master project documentation
├── requirements.txt                   # Dependency specifications
├── configs/
│   ├── ppe_frontal_train.yaml         # YOLO training configuration
│   ├── data_viewpoints.yaml           # Metadata for cross-viewpoint evaluation splits
│   └── classes.yaml                   # Class definitions and compliance rules
├── data/
│   ├── dataset_downloader.py          # Procedural construction CCTV data generator & fetcher
│   ├── synthetic_viewpoint_aug.py     # 3D projective homography & camera warp engine
│   └── splits/                        # Partitioned YOLO format datasets (frontal, overhead, side, far)
├── src/
│   ├── model.py                       # Single-stage detector architecture & wrapper
│   ├── train.py                       # Training pipeline on frontal viewpoint
│   ├── evaluate_viewpoints.py         # Cross-viewpoint generalization benchmark runner
│   ├── compliance_engine.py           # Spatial anatomical association & safety violation logic
│   ├── metrics_calculator.py          # IoU, NMS, mAP@0.5, mAP@0.5:0.95 computation
│   └── visualizer.py                  # Bounding box rendering & failure comparison grid
├── reports/
│   ├── cross_viewpoint_map_drop.py    # Report & chart generator
│   └── generated/                     # Output figures, tables, and Markdown report
├── demo/
│   ├── app.py                         # Interactive Streamlit web dashboard
│   └── infer_cli.py                   # Command-line testing script
└── docs/
    ├── SYLLABUS_MAPPING.md            # Mapping to Enterprise AI units, COs, and practicals
    ├── VIVA_QUESTIONS_ANSWERS.md      # 10+ standard viva voce questions & answers
    └── ARCHITECTURE_SPEC.md           # Mathematical formulations (losses, homography)
```
