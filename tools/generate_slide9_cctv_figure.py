"""
Generates high-resolution graphical figures, diagrams, and visual cards
for the 10-slide PowerPoint presentation and HTML slide deck.
Slide 9 is now 100% focused on Industrial CCTV Deployment & Automated Alerting (Zero IoT/ESP32).
"""
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from PIL import Image, ImageDraw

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
# FIG 8: Slide 9 - Industrial CCTV Deployment & Automated Safety Alerting
# ============================================================================
def gen_fig_cctv_deployment():
    fig, ax = plt.subplots(figsize=(8, 4.5), facecolor=BG_COLOR)
    ax.set_facecolor(CARD_BG)
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    rect = patches.FancyBboxPatch((0.2, 0.2), 11.6, 7.6, boxstyle="round,pad=0.2",
                                  fc=CARD_BG, ec=BORDER_COLOR, lw=1.5)
    ax.add_patch(rect)

    ax.text(6.0, 7.3, "Industrial Multi-Camera CCTV Deployment & Alerting", color=CYAN, fontsize=12, fontweight='bold', ha='center')

    # Column 1: Video Sources
    ax.add_patch(patches.FancyBboxPatch((0.6, 1.2), 2.8, 5.2, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=CYAN, lw=2))
    ax.text(2.0, 6.0, "CCTV Video Feeds", color=CYAN, fontsize=10, fontweight='bold', ha='center')
    
    feeds = [
        ("Cam 1: Frontal CCTV", "USB / RTSP (0°-15°)", GREEN, 4.7),
        ("Cam 2: Overhead CCTV", "Ceiling Mount (75°)", CORAL, 3.2),
        ("Cam 3: Perimeter Feed", "Wide Angle (50m)", AMBER, 1.7)
    ]
    for name, desc, col, y in feeds:
        ax.add_patch(patches.Rectangle((0.8, y-0.4), 2.4, 0.9, fc=CARD_BG, ec=col, lw=1))
        ax.text(2.0, y+0.1, name, color=col, fontsize=7.5, fontweight='bold', ha='center')
        ax.text(2.0, y-0.25, desc, color=TEXT_LIGHT, fontsize=6.5, ha='center')

    # Arrow to Central Engine
    ax.annotate("", xy=(3.8, 3.8), xytext=(3.5, 3.8), arrowprops=dict(arrowstyle="->", color=CYAN, lw=2))

    # Column 2: Central AI Processing Engine
    ax.add_patch(patches.FancyBboxPatch((3.9, 1.2), 3.8, 5.2, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=GREEN, lw=2))
    ax.text(5.8, 6.0, "Real-Time AI Safety Engine", color=GREEN, fontsize=10, fontweight='bold', ha='center')
    
    engine_steps = [
        ("Multi-Threaded Frame Decoupler", "Async 60 FPS Capture", TEAL, 4.8),
        ("YOLOv8 Single-Stage Inference", "TensorRT / PyTorch (35ms)", GREEN, 3.5),
        ("Spatial Rule Auditor", "Head, Torso, Hands Zones", CYAN, 2.2)
    ]
    for title, desc, col, y in engine_steps:
        ax.add_patch(patches.Rectangle((4.2, y-0.4), 3.2, 0.9, fc=CARD_BG, ec=col, lw=1))
        ax.text(5.8, y+0.1, title, color=col, fontsize=8, fontweight='bold', ha='center')
        ax.text(5.8, y-0.25, desc, color=TEXT_LIGHT, fontsize=7, ha='center')

    # Arrow to Outputs
    ax.annotate("", xy=(8.1, 3.8), xytext=(7.8, 3.8), arrowprops=dict(arrowstyle="->", color=GREEN, lw=2))

    # Column 3: Automated Safety Actions
    ax.add_patch(patches.FancyBboxPatch((8.2, 1.2), 3.2, 5.2, boxstyle="round,pad=0.1", fc=BG_COLOR, ec=AMBER, lw=2))
    ax.text(9.8, 6.0, "Automated Outputs", color=AMBER, fontsize=10, fontweight='bold', ha='center')

    actions = [
        ("Live HUD Display", "Side-by-Side Dual Stream", CYAN, 4.8),
        ("Incident Event Logger", "Database Violation Logs", AMBER, 3.5),
        ("Acoustic / Visual Sirens", "Instant Site Alarm Dispatch", CORAL, 2.2)
    ]
    for title, desc, col, y in actions:
        ax.add_patch(patches.Rectangle((8.4, y-0.4), 2.8, 0.9, fc=CARD_BG, ec=col, lw=1))
        ax.text(9.8, y+0.1, title, color=col, fontsize=8, fontweight='bold', ha='center')
        ax.text(9.8, y-0.25, desc, color=TEXT_LIGHT, fontsize=7, ha='center')

    plt.tight_layout()
    path = os.path.join(OUT_DIR, "fig_slide9_cctv_deployment.png")
    plt.savefig(path, dpi=200, bbox_inches='tight', facecolor=BG_COLOR)
    plt.close()
    print("Saved:", path)

if __name__ == "__main__":
    gen_fig_cctv_deployment()
