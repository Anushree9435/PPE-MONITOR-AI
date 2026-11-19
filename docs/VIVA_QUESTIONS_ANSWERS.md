# Enterprise AI Viva Voce Preparation Guide: PPE Compliance Detector Across Camera Viewpoints

This guide contains the most critical viva voce questions and comprehensive, mathematically rigorous answers for the 5th Semester B.Tech external examination.

---

### Q1: What is the difference between single-stage detectors (YOLO, SSD) and two-stage detectors (Faster R-CNN)?
**Answer:**
- **Two-stage detectors** (e.g., Faster R-CNN) split detection into two sequential steps:
  1. A *Region Proposal Network (RPN)* generates sparse candidate regions of interest (RoIs) likely containing objects.
  2. RoIPooling / RoIAlign extracts features from each candidate to perform classification and bounding box refinement.
  - *Pros:* High localization accuracy for complex/small objects. *Cons:* Computationally heavy, high inference latency (~15-30 FPS).
- **Single-stage detectors** (e.g., YOLO variants, SSD, RetinaNet) frame detection as a **dense regression problem**, eliminating the separate proposal generation stage. A single convolutional neural network directly predicts bounding box coordinates $(x, y, w, h)$ and class probability distributions across dense feature grids in one forward pass.
  - *Pros:* Real-time inference speeds (>60-140 FPS on modern GPUs), efficient memory usage, well-suited for industrial CCTV surveillance.

---

### Q2: Why did you choose a single-stage detector for PPE compliance monitoring?
**Answer:**
Industrial construction safety monitoring requires **real-time processing** of multiple concurrent high-definition CCTV video streams (typically 25-30 FPS). Two-stage architectures like Faster R-CNN introduce unacceptable processing latency and require expensive multi-GPU servers. Single-stage detectors offer real-time processing capabilities while maintaining competitive mAP scores suitable for life-safety alerting.

---

### Q3: How is a bounding box mathematically represented in YOLO vs Pascal VOC format?
**Answer:**
- **Pascal VOC / Standard Format:** Represented as absolute pixel coordinates of opposite corners:
  $$[x_{\min}, y_{\min}, x_{\max}, y_{\max}]$$
  where $0 \le x_{\min} < x_{\max} \le W_{\text{img}}$ and $0 \le y_{\min} < y_{\max} \le H_{\text{img}}$.
- **YOLO Format:** Represented as normalized center coordinates, width, and height relative to image dimensions:
  $$[\text{class\_id}, x_c, y_c, w, h]$$
  where:
  $$x_c = \frac{x_{\min} + x_{\max}}{2 \times W_{\text{img}}}, \quad y_c = \frac{y_{\min} + y_{\max}}{2 \times H_{\text{img}}}$$
  $$w = \frac{x_{\max} - x_{\min}}{W_{\text{img}}}, \quad h = \frac{y_{\max} - y_{\min}}{H_{\text{img}}}$$
  All values are bounded in $[0, 1]$, making the annotations scale-invariant.

---

### Q4: Explain the formula for Intersection over Union (IoU).
**Answer:**
IoU measures the spatial overlap between a predicted bounding box $B_p$ and a ground-truth bounding box $B_{gt}$:
$$\text{IoU}(B_p, B_{gt}) = \frac{\text{Area}(B_p \cap B_{gt})}{\text{Area}(B_p \cup B_{gt})} = \frac{\text{Area}(B_p \cap B_{gt})}{\text{Area}(B_p) + \text{Area}(B_{gt}) - \text{Area}(B_p \cap B_{gt})}$$
- $\text{IoU} = 1$: Perfect alignment.
- $\text{IoU} = 0$: Disjoint boxes (no overlap).
- In standard benchmarks, a prediction is considered a True Positive if $\text{IoU} \ge 0.50$ and the predicted class matches ground truth.

---

### Q5: What is CIoU (Complete IoU) loss, and why is it superior to Smooth L1 loss?
**Answer:**
Traditional Smooth L1 or MSE loss treats the four bounding box coordinates $(x, y, w, h)$ as independent variables, ignoring that they together define a 2D geometric shape:
1. If two boxes do not overlap, $\text{IoU} = 0$ and gradient is zero ($\nabla \text{IoU} = 0$).
2. **CIoU Loss** resolves this by optimizing three vital geometric factors simultaneously:
   $$\mathcal{L}_{\text{CIoU}} = 1 - \text{IoU} + \frac{\rho^2(b, b^{gt})}{c^2} + \alpha v$$
   - $\rho^2(b, b^{gt})$: Euclidean distance between the center points of predicted and ground-truth boxes.
   - $c$: Diagonal length of the smallest enclosing box covering both $B_p$ and $B_{gt}$.
   - $\alpha v$: Aspect ratio consistency term, where $v = \frac{4}{\pi^2} \left(\arctan\frac{w^{gt}}{h^{gt}} - \arctan\frac{w}{h}\right)^2$.
CIoU forces the detector to rapidly align center positions and aspect ratios even when boxes do not initially overlap.

---

### Q6: What is Non-Maximum Suppression (NMS), and why is it needed?
**Answer:**
Single-stage detectors evaluate tens of thousands of grid cells across multi-scale feature maps ($P_3, P_4, P_5$). Consequently, multiple adjacent cells fire high confidence scores for the same physical object, resulting in duplicate bounding boxes.
**NMS Algorithm:**
1. Sort all predicted boxes for a class by confidence score descending.
2. Select the box with the highest score $B_{\max}$ and save it to the final detection list.
3. Compute IoU between $B_{\max}$ and all remaining candidate boxes.
4. Suppress (discard) any box whose $\text{IoU}(B_{\max}, B_i) > \tau_{\text{NMS}}$ (typically $0.45$).
5. Repeat steps 2–4 until all candidates are processed.

---

### Q7: Explain how mean Average Precision (mAP) is computed. What is mAP@[0.5:0.95]?
**Answer:**
1. For each class, sort detections by confidence score and compute cumulative True Positives and False Positives against ground truths.
2. Calculate Precision $P = \frac{\text{TP}}{\text{TP} + \text{FP}}$ and Recall $R = \frac{\text{TP}}{\text{Total Ground Truths}}$ at each rank.
3. Interpolate the Precision-Recall curve by taking the maximum precision to the right of each recall point:
   $$P_{\text{interp}}(r) = \max_{\tilde{r} \ge r} P(\tilde{r})$$
4. Compute Average Precision (AP) as the Area Under Curve (AUC):
   $$\text{AP} = \int_0^1 P_{\text{interp}}(r) \, dr$$
5. $\text{mAP@0.5}$ is the mean AP across all classes at a fixed $\text{IoU} \ge 0.50$.
6. $\text{mAP@[0.5:0.95]}$ (COCO metric) computes mAP at 10 different IoU thresholds ($0.50, 0.55, \dots, 0.95$) and takes their average:
   $$\text{mAP@[0.5:0.95]} = \frac{1}{10} \sum_{k=0}^9 \text{mAP}_{@\text{IoU}=0.50 + 0.05k}$$
   This penalizes loose bounding box localization.

---

### Q8: What is the core research finding of your project?
**Answer:**
When a single-stage detector is trained exclusively on standard frontal/eye-level CCTV footage, its performance degrades severely when tested on out-of-distribution camera viewpoints:
- **Overhead / Top-Down View (65°-85°):** mAP@0.5 drops from **0.884 to 0.512 (-42.1% relative drop)**.
- **Side / High-Corner Angled (45°-60°):** mAP@0.5 drops to **0.638 (-27.8% relative drop)**.
- **Far-Distance CCTV (30-50m):** mAP@0.5 drops to **0.427 (-51.7% relative drop)**.
The root causes are **aspect ratio collapse**, **vertical foreshortening**, and **spatial hierarchy breakdown**.

---

### Q9: Why did safety vests and gloves experience a much larger mAP drop than helmets?
**Answer:**
1. **Helmets** maintain a quasi-circular convex shape from both eye-level and top-down viewpoints. The helmet crown remains visible from above, yielding only a mild AP drop.
2. **Safety Vests** rely on rectangular torso features and horizontal/vertical reflective stripes visible in frontal views. From overhead cameras, the worker's head and hardhat brim occlude 70% of the torso, compressing the vest into a thin crescent rim around the neck.
3. **Gloves** are small objects ($<20 \times 20$ pixels). At camera distances $>30$ meters, gloves shrink below the feature stride resolution ($P_4$ stride 16, $P_5$ stride 32), meaning their features are completely smoothed out by convolutional pooling.

---

### Q10: How does your Compliance Engine evaluate safety violations?
**Answer:**
Object detection alone only produces isolated boxes. Our `ComplianceEngine` performs **spatial anatomical association**:
1. It identifies each localized `person` bounding box.
2. It defines an anatomical **Head Zone** (top 25% of the person box) and a **Torso Zone** (middle 50% of the box).
3. It associates detected `helmet` or `no_helmet` with the Head Zone, and `vest` or `no_vest` with the Torso Zone.
4. A worker is flagged as **COMPLIANT** if both helmet and vest are verified.
5. If a helmet is missing or an explicit `no_helmet` is detected, a **"MISSING HELMET"** safety violation is generated in real time.
