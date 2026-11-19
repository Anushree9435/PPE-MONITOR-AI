# Technical Architecture & Mathematical Specification
**Enterprise AI: Deep Learning for Computer Vision — PPE Viewpoint Detector**

---

## 1. Single-Stage Object Detector Architecture

Modern single-stage detectors (such as YOLOv8) eliminate the region proposal step (RPN) of two-stage detectors by treating object detection as a dense spatial regression and classification task across multi-scale feature grids.

### A. Feature Extraction Hierarchy (Backbone)
For an input image $I \in \mathbb{R}^{3 \times H \times W}$ (where $H = W = 640$):
1. **Stem:** Strided $3 \times 3$ convolution reducing spatial resolution to $320 \times 320$ (stride 2).
2. **Stage 1 (Stride 4):** Resolution $160 \times 160$, channels $C_1 = 64$.
3. **Stage 2 ($P_3$, Stride 8):** Resolution $80 \times 80$, channels $C_2 = 128$. Receptive field tailored for **small objects** (helmets, gloves, distant heads).
4. **Stage 3 ($P_4$, Stride 16):** Resolution $40 \times 40$, channels $C_3 = 256$. Receptive field tailored for **medium objects** (safety vests).
5. **Stage 4 ($P_5$, Stride 32):** Resolution $20 \times 20$, channels $C_4 = 512$. Receptive field tailored for **large objects** (full person bodies in foreground).

### B. Feature Aggregation Neck (PANet / FPN)
The neck establishes bidirectional feature pathways:
- **Top-Down Pathway:** Transports rich semantic context from $P_5$ down to $P_3$ using bilinear upsampling and lateral concatenation.
- **Bottom-Up Pathway:** Transports precise localization and boundary details from $P_3$ up to $P_5$ via strided convolutions.

### C. Decoupled Anchor-Free Detection Head
Traditional detectors used pre-defined anchor boxes. Our anchor-free architecture decouples classification and bounding box regression into separate parallel convolutional branches at each scale:
- **Classification Branch:** Outputs class logits $\hat{p} \in \mathbb{R}^{K \times H_s \times W_s}$ for $K = 6$ PPE classes.
- **Regression Branch:** Predicts the continuous distance from the grid cell center $(x_g, y_g)$ to the 4 bounding box edges $(l, t, r, b)$:
  $$x_1 = x_g - l, \quad y_1 = y_g - t, \quad x_2 = x_g + r, \quad y_2 = y_g + b$$

---

## 2. Multi-Task Objective Function

The detector is optimized end-to-end using a joint multi-task loss function:
$$\mathcal{L}_{\text{total}} = \lambda_{\text{box}} \mathcal{L}_{\text{CIoU}} + \lambda_{\text{cls}} \mathcal{L}_{\text{BCE}} + \lambda_{\text{dfl}} \mathcal{L}_{\text{DFL}}$$
where $\lambda_{\text{box}} = 7.5$, $\lambda_{\text{cls}} = 0.5$, $\lambda_{\text{dfl}} = 1.5$.

### A. Complete Intersection over Union (CIoU) Loss
$$\mathcal{L}_{\text{CIoU}} = 1 - \text{IoU} + \frac{\rho^2(b, b^{gt})}{c^2} + \alpha v$$
where:
- $\text{IoU} = \frac{\text{Area}(B \cap B^{gt})}{\text{Area}(B \cup B^{gt})}$
- $\rho^2(b, b^{gt}) = (x_c - x_c^{gt})^2 + (y_c - y_c^{gt})^2$ (Euclidean center distance)
- $c = \sqrt{(\Delta x_{\text{enclosing}})^2 + (\Delta y_{\text{enclosing}})^2}$ (diagonal length of smallest bounding enclosure)
- $v = \frac{4}{\pi^2} \left(\arctan\frac{w^{gt}}{h^{gt}} - \arctan\frac{w}{h}\right)^2$ (aspect ratio penalty)
- $\alpha = \frac{v}{(1 - \text{IoU}) + v}$ (balancing coefficient)

### B. Binary Cross-Entropy (BCE) Classification Loss
For class $k \in \{1, \dots, K\}$:
$$\mathcal{L}_{\text{BCE}} = -\sum_{i=1}^{N} \left[ y_i \log(\sigma(\hat{y}_i)) + (1 - y_i)\log(1 - \sigma(\hat{y}_i)) \right]$$
where $\sigma(z) = \frac{1}{1 + e^{-z}}$ is the sigmoid activation function.

---

## 3. Geometric Viewpoint Modeling & Homography

Camera viewpoint shifts are modeled using 3D projective planar homography:

$$\begin{bmatrix} x' \\ y' \\ 1 \end{bmatrix} \sim H \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} h_{11} & h_{12} & h_{13} \\ h_{21} & h_{22} & h_{23} \\ h_{31} & h_{32} & h_{33} \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix}$$

- **Pitch (Elevation Angle $\theta \in [65^\circ, 85^\circ]$):**
  Introduces non-linear foreshortening along the vertical axis $y$. Ground plane distances shrink proportionally to $\cos\theta$, compressing tall human aspect ratios ($H/W \approx 2.8$) into compact squares ($H/W \approx 1.0$).
- **Yaw (Azimuth Angle $\phi \in [45^\circ, 60^\circ]$):**
  Introduces trapezoidal perspective distortion, causing asymmetric occlusion where near limbs occlude far torso regions.
- **Distance Scale ($d \in [30\text{m}, 50\text{m}]$):**
  The object bounding box area scales as $\mathcal{O}(1/d^2)$, reducing gloves to sub-pixel dimensions relative to $P_4 / P_5$ strides.
