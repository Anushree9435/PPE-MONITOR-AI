"""
Generates high-resolution graphical figures, diagrams, and visual cards
for the 10-slide PowerPoint presentation and HTML slide deck.
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
from PIL import Image, ImageDraw, ImageFont

OUT_DIR = r".\docs\assets\presentation_figures"
os.makedirs(OUT_DIR, exist_ok=True)

# Styling Constants
BG_COLOR = "#0F172A"
CARD_BG = "#1E293B"
BORDER_COLOR = "#334155"
CYAN = "#38BDF8"
TEAL = "#14B8A6"
GREEN = "#10B981"
CORAL = "#EF4444"
AMBER = "#F59E0B"
TEXT_WHITE = "#F8FAFC"
TEXT_MUTED = "#94A3B8"
TEXT_LIGHT = "#CBD5E1"

plt.rcParams['font.sans-serif'] = 'DejaVu Sans'
plt.rcParams['axes.edgecolor'] = BORDER_COLOR

# ============================================================================
# FIG 1: Slide 2 - The Frontal Bias Trap (0° vs 75° Camera Perspective)
# ============================================================================
def gen_fig_viewpoint_bias():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 4.5), facecolor=BG_COLOR)
    for ax in (ax1, ax2):
        ax.set_facecolor(CARD_BG)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        # Border
        rect = patches.FancyBboxPatch((0.2, 0.2), 9.6, 9.6, boxstyle="round,pad=0.2",
                                      fc=CARD_BG, ec=BORDER_COLOR, lw=1.5)
        ax.add_patch(rect)

    # Left: Frontal CCTV (In-Distribution)
    ax1.text(5, 9.0, "Frontal CCTV (In-Distribution)", color=CYAN, fontsize=12, fontweight='bold', ha='center')
    ax1.text(5, 8.3, "Elevation: 0° - 15° | Distance: 5-10m", color=TEXT_MUTED, fontsize=9, ha='center')
    
    # Camera Icon
    ax1.add_patch(patches.Rectangle((0.8, 6.8), 1.2, 0.8, fc=CYAN, ec=TEXT_WHITE, lw=1))
    ax1.plot([2.0, 4.5], [7.2, 7.5], color=CYAN, lw=1.5, ls='--')
    ax1.text(1.4, 6.3, "CCTV Cam\n(Eye Level)", color=CYAN, fontsize=8, ha='center')

    # Worker Graphic Frontal
    # Head + Helmet
    ax1.add_patch(patches.Circle((6.5, 7.2), 0.6, fc=AMBER, ec=TEXT_WHITE, lw=1.5))
    ax1.text(6.5, 7.1, "Hardhat", color="#000", fontsize=7, fontweight='bold', ha='center')
    # Torso + Vest
    ax1.add_patch(patches.Rectangle((5.7, 4.2), 1.6, 2.3, fc=GREEN, ec=TEXT_WHITE, lw=1.5))
    ax1.text(6.5, 5.3, "Safety Vest\n(100% Visible)", color="#000", fontsize=8, fontweight='bold', ha='center')
    # Legs
    ax1.add_patch(patches.Rectangle((5.8, 1.8), 0.5, 2.4, fc="#3B82F6", ec=TEXT_WHITE))
    ax1.add_patch(patches.Rectangle((6.7, 1.8), 0.5, 2.4, fc="#3B82F6", ec=TEXT_WHITE))
    
    # Bounding Box
    ax1.add_patch(patches.Rectangle((5.4, 1.6), 2.2, 6.4, fc='none', ec=GREEN, lw=2, ls='-'))
    ax1.text(6.5, 0.8, "Aspect Ratio 1:2.9 | mAP: 90.0%\nFull Anatomical Visibility", color=GREEN, fontsize=8.5, ha='center', fontweight='bold')

    # Right: Overhead CCTV (Out-of-Distribution)
    ax2.text(5, 9.0, "Overhead CCTV (Out-of-Distribution)", color=CORAL, fontsize=12, fontweight='bold', ha='center')
    ax2.text(5, 8.3, "Elevation: 65° - 85° | Height: 8-12m", color=TEXT_MUTED, fontsize=9, ha='center')

    # Overhead Camera Icon
    ax2.add_patch(patches.Rectangle((4.4, 7.8), 1.2, 0.8, fc=CORAL, ec=TEXT_WHITE, lw=1))
    ax2.plot([5.0, 5.0], [7.8, 5.5], color=CORAL, lw=1.5, ls='--')
    ax2.text(5.0, 8.8, "Ceiling Mount", color=CORAL, fontsize=8, ha='center')

    # Overhead Worker (Top-Down Foreshortened)
    # Head covers body
    ax2.add_patch(patches.Circle((5.0, 4.8), 1.4, fc=AMBER, ec=TEXT_WHITE, lw=2))
    ax2.text(5.0, 4.7, "Hardhat Crown\n(Occludes Vest)", color="#000", fontsize=8, fontweight='bold', ha='center')
    # Small vest shoulder slivers
    ax2.add_patch(patches.Ellipse((5.0, 4.8), 3.6, 2.0, fc='none', ec=CORAL, lw=2, ls=':'))
    
    # Bounding Box (Circular / 1:1)
    ax2.add_patch(patches.Rectangle((3.1, 3.2), 3.8, 3.3, fc='none', ec=CORAL, lw=2))
    ax2.text(5.0, 1.4, "Aspect Ratio 1:1.0 (Collapsed)\nmAP: 46.2% (-48.8% Drop!)\nVest Occluded by Helmet Brim", 
             color=CORAL, fontsize=8.5, ha='center', fontweight='bold')

    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig_slide2_viewpoint_bias.png")
    plt.savefig(path, dpi=200, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print("Saved:", path)

# ============================================================================
# FIG 2: Slide 3 - Multi-Scale Feature Pyramid & Receptive Field
# ============================================================================
def gen_fig_feature_pyramid():
    fig, ax = plt.subplots(figsize=(8, 4.2), facecolor=BG_COLOR)
    ax.set_facecolor(BG_COLOR)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis('off')

    # Input Image Box
    ax.add_patch(patches.FancyBboxPatch((0.5, 2.2), 2.2, 2.6, boxstyle="round,pad=0.1", fc=CARD_BG, ec=CYAN, lw=2))
    ax.text(1.6, 3.8, "Input Frame\n640 x 640 x 3", color=TEXT_WHITE, fontsize=10, ha='center', fontweight='bold')
    ax.text(1.6, 2.6, "Letterbox Norm\n[0.0, 1.0]", color=CYAN, fontsize=8, ha='center')

    # Arrow to Backbone
    ax.annotate("", xy=(3.4, 3.5), xytext=(2.8, 3.5), arrowprops=dict(arrowstyle="->", color=CYAN, lw=2))

    # Pyramid Levels (P3, P4, P5)
    levels = [
        ("P3 Head (Stride 8)", "80 x 80 x 128", "Small PPE (Helmets, Gloves)", GREEN, 5.0),
        ("P4 Head (Stride 16)", "40 x 40 x 256", "Medium PPE (Safety Vests)", TEAL, 3.5),
        ("P5 Head (Stride 32)", "20 x 20 x 512", "Large Context (Full Bodies)", CYAN, 2.0)
    ]

    for name, res, target, col, y in levels:
        # Box
        ax.add_patch(patches.FancyBboxPatch((3.5, y-0.5), 3.2, 1.0, boxstyle="round,pad=0.1", fc=CARD_BG, ec=col, lw=2))
        ax.text(5.1, y+0.1, name, color=col, fontsize=9.5, fontweight='bold', ha='center')
        ax.text(5.1, y-0.3, res, color=TEXT_MUTED, fontsize=8, ha='center')

        # Arrow to Target
        ax.annotate("", xy=(7.4, y), xytext=(6.8, y), arrowprops=dict(arrowstyle="->", color=col, lw=1.5))

        # Target badge
        ax.add_patch(patches.FancyBboxPatch((7.5, y-0.45), 3.8, 0.9, boxstyle="round,pad=0.1", fc=CARD_BG, ec=BORDER_COLOR, lw=1))
        ax.text(9.4, y, target, color=TEXT_WHITE, fontsize=9, fontweight='bold', ha='center')

    # Receptive Field Callout at bottom
    ax.add_patch(patches.FancyBboxPatch((0.5, 0.3), 10.8, 1.0, boxstyle="round,pad=0.1", fc=CARD_BG, ec=AMBER, lw=1.5))
    ax.text(5.9, 0.8, "Mathematical Receptive Field Limitation: RF_l = RF_(l-1) + (k_l - 1) * Prod(s_i)", color=AMBER, fontsize=9, fontweight='bold', ha='center')
    ax.text(5.9, 0.45, "At 40m distance, a 10x10 px glove spans < 0.31 grid cells on P5 (Stride 32) -> Sub-pixel signal attenuation!", color=TEXT_LIGHT, fontsize=8, ha='center')

    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig_slide3_feature_pyramid.png")
    plt.savefig(path, dpi=200, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print("Saved:", path)

# ============================================================================
# FIG 3: Slide 4 - Decoupled Head & CIoU Loss Formulation
# ============================================================================
def gen_fig_decoupled_ciou():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 4.3), facecolor=BG_COLOR)
    for ax in (ax1, ax2):
        ax.set_facecolor(CARD_BG)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        rect = patches.FancyBboxPatch((0.2, 0.2), 9.6, 9.6, boxstyle="round,pad=0.2",
                                      fc=CARD_BG, ec=BORDER_COLOR, lw=1.5)
        ax.add_patch(rect)

    # Left: Decoupled Head Architecture
    ax1.text(5, 9.0, "Decoupled Anchor-Free Detection Head", color=CYAN, fontsize=11, fontweight='bold', ha='center')
    
    # Feature Input
    ax1.add_patch(patches.FancyBboxPatch((0.8, 4.0), 2.2, 2.0, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=BORDER_COLOR, lw=1.5))
    ax1.text(1.9, 5.2, "Feature Map\n(P3, P4, P5)", color=TEXT_WHITE, fontsize=9, ha='center', fontweight='bold')
    
    # Split Arrows
    ax1.annotate("", xy=(3.8, 6.8), xytext=(3.1, 5.2), arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.5))
    ax1.annotate("", xy=(3.8, 3.2), xytext=(3.1, 4.8), arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.5))

    # Classification Branch
    ax1.add_patch(patches.FancyBboxPatch((3.9, 5.8), 5.4, 2.0, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=GREEN, lw=1.5))
    ax1.text(6.6, 7.1, "Classification Branch (BCE Loss)", color=GREEN, fontsize=9, fontweight='bold', ha='center')
    ax1.text(6.6, 6.2, "6 PPE Logits: helmet, vest, gloves, person...\nTranslation Invariance Optimized", color=TEXT_LIGHT, fontsize=7.5, ha='center')

    # Regression Branch
    ax1.add_patch(patches.FancyBboxPatch((3.9, 2.2), 5.4, 2.0, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=TEAL, lw=1.5))
    ax1.text(6.6, 3.5, "Regression Branch (CIoU + DFL)", color=TEAL, fontsize=9, fontweight='bold', ha='center')
    ax1.text(6.6, 2.6, "Offsets: (l, t, r, b) from grid center (xg, yg)\nTranslation Equivariance Optimized", color=TEXT_LIGHT, fontsize=7.5, ha='center')

    # Right: CIoU Geometric Diagram
    ax2.text(5, 9.0, "Complete IoU (CIoU) Loss Geometry", color=GREEN, fontsize=11, fontweight='bold', ha='center')
    
    # Enclosing Box C
    ax2.add_patch(patches.Rectangle((1.5, 2.0), 6.8, 5.5, fc='none', ec=BORDER_COLOR, lw=1.5, ls=':'))
    ax2.plot([1.5, 8.3], [2.0, 7.5], color=BORDER_COLOR, lw=1, ls='--')
    ax2.text(5.3, 4.3, "Diagonal c", color=TEXT_MUTED, fontsize=8, rotation=35)

    # Ground Truth Box (Green)
    ax2.add_patch(patches.Rectangle((2.0, 2.5), 3.5, 4.5, fc='none', ec=GREEN, lw=2))
    ax2.plot(3.75, 4.75, marker='o', color=GREEN, markersize=5)
    ax2.text(2.5, 6.7, "B_gt (w_gt, h_gt)", color=GREEN, fontsize=8, fontweight='bold')

    # Predicted Box (Cyan)
    ax2.add_patch(patches.Rectangle((3.2, 3.2), 4.5, 3.8, fc='none', ec=CYAN, lw=2))
    ax2.plot(5.45, 5.1, marker='o', color=CYAN, markersize=5)
    ax2.text(6.5, 3.5, "B_pred (w, h)", color=CYAN, fontsize=8, fontweight='bold')

    # Distance line rho
    ax2.plot([3.75, 5.45], [4.75, 5.1], color=CORAL, lw=2)
    ax2.text(4.6, 5.3, "rho^2", color=CORAL, fontsize=8, fontweight='bold')

    # CIoU equation box
    ax2.text(5, 1.2, "L_CIoU = 1 - IoU + [rho^2 / c^2] + alpha * v\nv penalizes aspect ratio collapse (w/h)", 
             color=TEXT_WHITE, fontsize=8, ha='center', fontweight='bold')

    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig_slide4_decoupled_ciou.png")
    plt.savefig(path, dpi=200, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print("Saved:", path)

# ============================================================================
# FIG 4: Slide 5 - The 4 Viewpoint Partitions
# ============================================================================
def gen_fig_viewpoint_domains():
    fig, axes = plt.subplots(2, 2, figsize=(8, 4.5), facecolor=BG_COLOR)
    domains = [
        ("Split A: Frontal CCTV", "0° - 15° Pitch | 5-10m Range", "In-Distribution (Baseline)", GREEN, "mAP@50: 0.900 (0.0% Drop)"),
        ("Split B: Side / Corner Angle", "45° - 60° Azimuth | 10-20m Range", "Moderate Yaw & Elevation", TEAL, "mAP@50: 0.824 (-8.4% Drop)"),
        ("Split C: Overhead CCTV", "65° - 85° High Angle | 6-15m Height", "Severe Pitch Covariate Shift", CORAL, "mAP@50: 0.462 (-48.8% Drop!)"),
        ("Split D: Far-Distance CCTV", "15° - 30° Tilt | 30-50m Range", "Extreme Scale Attenuation", AMBER, "mAP@50: 0.000 (-100% Collapse)")
    ]

    for ax, (title, geom, desc, col, metric) in zip(axes.flatten(), domains):
        ax.set_facecolor(CARD_BG)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        
        rect = patches.FancyBboxPatch((0.2, 0.2), 9.6, 9.6, boxstyle="round,pad=0.2",
                                      fc=CARD_BG, ec=col, lw=1.5)
        ax.add_patch(rect)
        
        ax.text(5, 8.2, title, color=col, fontsize=10.5, fontweight='bold', ha='center')
        ax.text(5, 6.7, geom, color=TEXT_LIGHT, fontsize=8.5, ha='center')
        ax.text(5, 5.0, desc, color=TEXT_MUTED, fontsize=8, ha='center', style='italic')
        
        # Metric badge
        ax.add_patch(patches.FancyBboxPatch((0.8, 1.2), 8.4, 2.2, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=col, lw=1))
        ax.text(5, 2.2, metric, color=col, fontsize=9.5, fontweight='bold', ha='center')

    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig_slide5_viewpoint_domains.png")
    plt.savefig(path, dpi=200, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print("Saved:", path)

# ============================================================================
# FIG 5: Slide 6 - Anatomical Worker Association & Furniture Filter
# ============================================================================
def gen_fig_anatomical_engine():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 4.5), facecolor=BG_COLOR)
    for ax in (ax1, ax2):
        ax.set_facecolor(CARD_BG)
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.axis('off')
        rect = patches.FancyBboxPatch((0.2, 0.2), 9.6, 9.6, boxstyle="round,pad=0.2",
                                      fc=CARD_BG, ec=BORDER_COLOR, lw=1.5)
        ax.add_patch(rect)

    # Left: Anatomical Worker Zones
    ax1.text(5, 9.2, "Anatomical Hierarchy Association", color=CYAN, fontsize=11, fontweight='bold', ha='center')
    
    # Main Person Box
    ax1.add_patch(patches.Rectangle((1.5, 0.8), 3.5, 7.8, fc='none', ec=CYAN, lw=2))
    ax1.text(3.25, 8.8, "Worker (B_person)", color=CYAN, fontsize=8, fontweight='bold', ha='center')

    # Head Zone (0 - 30%)
    ax1.add_patch(patches.Rectangle((1.9, 6.5), 2.7, 1.9, fc='none', ec=AMBER, lw=2))
    ax1.text(7.2, 7.5, "HEAD ZONE (0-30%)\nWidth: 46%\n-> Helmet / No_Helmet", color=AMBER, fontsize=7.5, fontweight='bold')
    ax1.annotate("", xy=(4.6, 7.5), xytext=(5.6, 7.5), arrowprops=dict(arrowstyle="<-", color=AMBER, lw=1.5))

    # Torso Zone (25 - 68%)
    ax1.add_patch(patches.Rectangle((1.7, 3.8), 3.1, 2.6, fc='none', ec=GREEN, lw=2))
    ax1.text(7.2, 5.0, "TORSO ZONE (25-68%)\nWidth: 70%\n-> Vest / No_Vest", color=GREEN, fontsize=7.5, fontweight='bold')
    ax1.annotate("", xy=(4.8, 5.0), xytext=(5.6, 5.0), arrowprops=dict(arrowstyle="<-", color=GREEN, lw=1.5))

    # Hands Zone (60 - 95%)
    ax1.add_patch(patches.Rectangle((1.8, 1.2), 2.9, 1.8, fc='none', ec=TEAL, lw=2))
    ax1.text(7.2, 2.0, "HANDS ZONE (60-95%)\nCompact 28% x 16%\n-> Gloves / No_Gloves", color=TEAL, fontsize=7.5, fontweight='bold')
    ax1.annotate("", xy=(4.7, 2.0), xytext=(5.6, 2.0), arrowprops=dict(arrowstyle="<-", color=TEAL, lw=1.5))

    # Right: Architectural False-Alarm Filter
    ax2.text(5, 9.2, "Architectural False-Positive Filter", color=CORAL, fontsize=11, fontweight='bold', ha='center')
    
    # Room Frame Mockup
    ax2.add_patch(patches.Rectangle((1.0, 1.0), 8.0, 7.5, fc=BG_COLOR, ec=BORDER_COLOR, lw=1.5))
    ax2.text(5.0, 8.0, "Camera Viewport (640 x 480)", color=TEXT_MUTED, fontsize=8, ha='center')

    # Cupboard Edge (Rejected)
    ax2.add_patch(patches.Rectangle((1.2, 1.2), 2.2, 6.8, fc="#451A03", ec=CORAL, lw=2, ls='--'))
    ax2.text(2.3, 4.5, "Wardrobe Door\n(Spans y1<=6%,\nh>=82%)\nREJECTED\nAS FURNITURE", color=CORAL, fontsize=7.5, ha='center', fontweight='bold')

    # Real Human (Accepted)
    ax2.add_patch(patches.Rectangle((5.0, 2.0), 2.2, 5.0, fc='none', ec=GREEN, lw=2))
    ax2.text(6.1, 4.5, "Real Worker\n(Dynamic y, h)\nACCEPTED\nFOR PPE AUDIT", color=GREEN, fontsize=7.5, ha='center', fontweight='bold')

    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig_slide6_anatomical_engine.png")
    plt.savefig(path, dpi=200, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print("Saved:", path)

# ============================================================================
# FIG 6: Slide 7 - Frontal vs Overhead Detection Comparison Composite
# ============================================================================
def gen_fig_detection_comparison():
    img_f_path = r".\reports\generated\annotated_test_front_0000.jpg"
    img_o_path = r".\reports\generated\annotated_test_overhead_0000.jpg"

    if os.path.exists(img_f_path) and os.path.exists(img_o_path):
        im_f = Image.open(img_f_path).convert('RGB')
        im_o = Image.open(img_o_path).convert('RGB')
        
        # Resize both to same height
        h = 400
        w_f = int(im_f.width * (h / im_f.height))
        w_o = int(im_o.width * (h / im_o.height))
        im_f = im_f.resize((w_f, h), Image.Resampling.LANCZOS)
        im_o = im_o.resize((w_o, h), Image.Resampling.LANCZOS)
        
        total_w = w_f + w_o + 40
        total_h = h + 80
        comp = Image.new('RGB', (total_w, total_h), (15, 23, 42))
        
        comp.paste(im_f, (15, 60))
        comp.paste(im_o, (w_f + 25, 60))
        
        draw = ImageDraw.Draw(comp)
        draw.text((20, 20), "Frontal CCTV (In-Distribution): 90.0% mAP", fill=(16, 185, 129))
        draw.text((w_f + 30, 20), "Overhead CCTV (OOD): 46.2% mAP (-48.8% DROP)", fill=(239, 68, 68))
        
        path = os.path.join(OUT_DIR, "fig_slide7_detection_comparison.png")
        comp.save(path)
        print("Saved:", path)

# ============================================================================
# FIG 7: Slide 8 - 60 FPS Async Multi-Threaded Engine
# ============================================================================
def gen_fig_system_architecture():
    fig, ax = plt.subplots(figsize=(8, 4.3), facecolor=BG_COLOR)
    ax.set_facecolor(CARD_BG)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 7)
    ax.axis('off')
    rect = patches.FancyBboxPatch((0.2, 0.2), 11.6, 6.6, boxstyle="round,pad=0.2",
                                  fc=CARD_BG, ec=BORDER_COLOR, lw=1.5)
    ax.add_patch(rect)

    ax.text(6.0, 6.2, "60 FPS Asynchronous Multi-Threaded Video Pipeline", color=CYAN, fontsize=12, fontweight='bold', ha='center')

    # 4 Pipeline Stages
    stages = [
        ("Camera Capture", "OpenCV USB/RTSP\nThread (60 FPS)", CYAN, 1.6),
        ("Async Inference", "AsyncPPEWorker\nYOLO Tensor (35ms)", GREEN, 4.5),
        ("Double Buffer", "Lock-Protected\nRing Buffer", TEAL, 7.4),
        ("UI Stream", "TurboJPEG (20KB)\nDOM Throttle (4Hz)", AMBER, 10.3)
    ]

    for title, desc, col, x in stages:
        ax.add_patch(patches.FancyBboxPatch((x-1.2, 2.5), 2.4, 2.6, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=col, lw=2))
        ax.text(x, 4.4, title, color=col, fontsize=9.5, fontweight='bold', ha='center')
        ax.text(x, 3.2, desc, color=TEXT_LIGHT, fontsize=8, ha='center')

        # Arrow to next
        if x < 10.0:
            ax.annotate("", xy=(x+1.4, 3.8), xytext=(x+1.0, 3.8), arrowprops=dict(arrowstyle="->", color=TEXT_MUTED, lw=2))

    # Bottom Callout Box
    ax.add_patch(patches.FancyBboxPatch((0.8, 0.6), 10.4, 1.4, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=GREEN, lw=1.5))
    ax.text(6.0, 1.5, "Performance Breakthrough: 40x Bandwidth Reduction + 0 Video Stutter", color=GREEN, fontsize=10, fontweight='bold', ha='center')
    ax.text(6.0, 1.0, "Raw frames (1.2 MB) -> TurboJPEG (20 KB) byte streaming keeps browser rendering at full 60 FPS without UI lockup.", color=TEXT_LIGHT, fontsize=8, ha='center')

    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig_slide8_system_architecture.png")
    plt.savefig(path, dpi=200, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print("Saved:", path)

# ============================================================================
# FIG 8: Slide 9 - ESP32 Cyber-Physical Smart Helmet Matrix
# ============================================================================
def gen_fig_iot_hardhat():
    fig, ax = plt.subplots(figsize=(8, 4.5), facecolor=BG_COLOR)
    ax.set_facecolor(CARD_BG)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    rect = patches.FancyBboxPatch((0.2, 0.2), 11.6, 7.6, boxstyle="round,pad=0.2",
                                  fc=CARD_BG, ec=BORDER_COLOR, lw=1.5)
    ax.add_patch(rect)

    ax.text(6.0, 7.3, "ESP32 IoT Smart Helmet Matrix (Multi-Modal Edge Safety)", color=AMBER, fontsize=12, fontweight='bold', ha='center')

    # Central Helmet Outline
    ax.add_patch(patches.Ellipse((6.0, 4.2), 4.2, 3.0, fc="#78350F", ec=AMBER, lw=2.5))
    ax.add_patch(patches.Rectangle((4.8, 3.2), 2.4, 1.8, fc=BG_COLOR, ec=CYAN, lw=2))
    ax.text(6.0, 4.3, "ESP32 MCU", color=CYAN, fontsize=9.5, fontweight='bold', ha='center')
    ax.text(6.0, 3.7, "Dual-Core 240MHz\nWi-Fi / BLE", color=TEXT_LIGHT, fontsize=7.5, ha='center')

    # 4 Sensors Around Helmet
    sensors = [
        ("MPU6050 6-Axis IMU", "Trauma & Fall (>4.5G)\n50ms Trigger Response", CORAL, (1.8, 4.8), (4.8, 4.4)),
        ("DHT22 Environment", "Heat Stress (>42°C)\nHumidity (>85%) Alert", TEAL, (1.8, 1.8), (4.8, 3.5)),
        ("MQ-7 Toxic Gas", "Carbon Monoxide (CO)\nConfined Space Spikes", AMBER, (10.2, 4.8), (7.2, 4.4)),
        ("Emergency SOS", "Manual Panic Button\nImmediate Dispatch", GREEN, (10.2, 1.8), (7.2, 3.5))
    ]

    for title, desc, col, (bx, by), (tx, ty) in sensors:
        # Sensor Box
        ax.add_patch(patches.FancyBboxPatch((bx-1.4, by-0.9), 2.8, 1.8, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=col, lw=2))
        ax.text(bx, by+0.4, title, color=col, fontsize=8.5, fontweight='bold', ha='center')
        ax.text(bx, by-0.3, desc, color=TEXT_LIGHT, fontsize=7.5, ha='center')
        
        # Link line
        ax.plot([bx + (1.2 if bx < 6 else -1.2), tx], [by, ty], color=col, lw=1.5, ls='--')

    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig_slide9_iot_hardhat.png")
    plt.savefig(path, dpi=200, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print("Saved:", path)

if __name__ == "__main__":
    gen_fig_viewpoint_bias()
    gen_fig_feature_pyramid()
    gen_fig_decoupled_ciou()
    gen_fig_viewpoint_domains()
    gen_fig_anatomical_engine()
    gen_fig_detection_comparison()
    gen_fig_system_architecture()
    gen_fig_iot_hardhat()
    print("All presentation figures successfully generated in:", OUT_DIR)
