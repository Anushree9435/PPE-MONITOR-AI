"""
High-Tech Industrial Surveillance HUD Visualizer
Smart Safety Construction Site Monitoring Platform
"""

import cv2
import time
import numpy as np
from typing import List, Dict, Any


CLASS_COLORS = {
    "helmet": (0, 255, 136),       # Neon Safety Green
    "no_helmet": (60, 60, 255),     # Alert Red
    "vest": (0, 255, 136),         # Neon Safety Green
    "no_vest": (60, 60, 255),      # Alert Red
    "gloves": (0, 255, 136),       # Neon Safety Green
    "no_gloves": (60, 60, 255),    # Alert Red
    "person": (255, 255, 255)      # Clean White
}


def draw_hud_box(canvas: np.ndarray, x1: int, y1: int, x2: int, y2: int, color: tuple, label: str, thickness: int = 2):
    """
    Renders high-tech corner-bracket bounding boxes with sleek HUD reticles and headers.
    """
    h, w = canvas.shape[:2]
    x1, y1 = max(0, int(x1)), max(0, int(y1))
    x2, y2 = min(w - 1, int(x2)), min(h - 1, int(y2))
    box_w = x2 - x1
    box_h = y2 - y1

    if box_w <= 4 or box_h <= 4:
        return

    # Solid high-visibility bounding box border (Bounding Box standard)
    cv2.rectangle(canvas, (x1, y1), (x2, y2), color, max(2, thickness), cv2.LINE_AA)

    # High-tech corner bracket accents (length = 22% of dimension, capped between 10 and 28 px)
    c_len = min(max(int(min(box_w, box_h) * 0.22), 10), 28)

    # Top-Left
    cv2.line(canvas, (x1, y1), (x1 + c_len, y1), color, thickness + 2, cv2.LINE_AA)
    cv2.line(canvas, (x1, y1), (x1, y1 + c_len), color, thickness + 2, cv2.LINE_AA)
    cv2.circle(canvas, (x1, y1), 3, color, -1)

    # Top-Right
    cv2.line(canvas, (x2, y1), (x2 - c_len, y1), color, thickness + 2, cv2.LINE_AA)
    cv2.line(canvas, (x2, y1), (x2, y1 + c_len), color, thickness + 2, cv2.LINE_AA)
    cv2.circle(canvas, (x2, y1), 3, color, -1)

    # Bottom-Left
    cv2.line(canvas, (x1, y2), (x1 + c_len, y2), color, thickness + 2, cv2.LINE_AA)
    cv2.line(canvas, (x1, y2), (x1, y2 - c_len), color, thickness + 2, cv2.LINE_AA)
    cv2.circle(canvas, (x1, y2), 3, color, -1)

    # Bottom-Right
    cv2.line(canvas, (x2, y2), (x2 - c_len, y2), color, thickness + 2, cv2.LINE_AA)
    cv2.line(canvas, (x2, y2), (x2, y2 - c_len), color, thickness + 2, cv2.LINE_AA)
    cv2.circle(canvas, (x2, y2), 3, color, -1)

    # Center target reticle crosshair
    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
    cv2.line(canvas, (cx - 6, cy), (cx + 6, cy), color, 1, cv2.LINE_AA)
    cv2.line(canvas, (cx, cy - 6), (cx, cy + 6), color, 1, cv2.LINE_AA)

    # High-tech label badge with crisp border
    if label:
        (lw, lh), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.44, 1)
        badge_y1 = max(0, y1 - lh - 10)
        badge_y2 = y1
        badge_x2 = min(w - 1, x1 + lw + 14)

        # Dark translucent background banner
        sub_img = canvas[badge_y1:badge_y2, x1:badge_x2]
        if sub_img.shape[0] > 0 and sub_img.shape[1] > 0:
            black_rect = np.zeros(sub_img.shape, dtype=np.uint8)
            res = cv2.addWeighted(sub_img, 0.20, black_rect, 0.80, 1.0)
            canvas[badge_y1:badge_y2, x1:badge_x2] = res

        # Badge border
        cv2.rectangle(canvas, (x1, badge_y1), (badge_x2, badge_y2), color, 2, cv2.LINE_AA)
        # Small accent block
        cv2.rectangle(canvas, (x1, badge_y1), (x1 + 4, badge_y2), color, -1)
        # Text
        cv2.putText(canvas, label, (x1 + 8, y1 - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.40, (255, 255, 255), 1, cv2.LINE_AA)


def draw_hud_camera_telemetry(img: np.ndarray, cam_name: str = "CAM-01 [LIVE]", fps: float = 30.0, accent_color: tuple = (0, 255, 136)) -> np.ndarray:
    """
    Overlays military/industrial surveillance HUD telemetry onto the camera canvas.
    """
    canvas = img.copy()
    h, w = canvas.shape[:2]

    # Top-left camera ID & recording indicator
    rec_color = (0, 0, 255) if int(time.time() * 2) % 2 == 0 else (100, 100, 255)
    cv2.circle(canvas, (16, 18), 5, rec_color, -1)
    cv2.putText(canvas, f"{cam_name}", (28, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.45, accent_color, 1, cv2.LINE_AA)

    # Top-right timestamp and FPS
    curr_time = time.strftime("%H:%M:%S")
    fps_text = f"{curr_time} | {fps:.1f} FPS"
    (tw, th), _ = cv2.getTextSize(fps_text, cv2.FONT_HERSHEY_SIMPLEX, 0.42, 1)
    cv2.putText(canvas, fps_text, (w - tw - 12, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (200, 220, 240), 1, cv2.LINE_AA)

    # Complete HUD outer border frame
    cv2.rectangle(canvas, (1, 1), (w - 2, h - 2), (45, 55, 75), 1, cv2.LINE_AA)

    # High-contrast screen corner cyber brackets
    corner_sz = 22
    g_col = accent_color
    # TL
    cv2.line(canvas, (2, 2), (2 + corner_sz, 2), g_col, 2, cv2.LINE_AA)
    cv2.line(canvas, (2, 2), (2, 2 + corner_sz), g_col, 2, cv2.LINE_AA)
    # TR
    cv2.line(canvas, (w - 3, 2), (w - 3 - corner_sz, 2), g_col, 2, cv2.LINE_AA)
    cv2.line(canvas, (w - 3, 2), (w - 3, 2 + corner_sz), g_col, 2, cv2.LINE_AA)
    # BL
    cv2.line(canvas, (2, h - 3), (2 + corner_sz, h - 3), g_col, 2, cv2.LINE_AA)
    cv2.line(canvas, (2, h - 3), (2, h - 3 - corner_sz), g_col, 2, cv2.LINE_AA)
    # BR
    cv2.line(canvas, (w - 3, h - 3), (w - 3 - corner_sz, h - 3), g_col, 2, cv2.LINE_AA)
    cv2.line(canvas, (w - 3, h - 3), (w - 3, h - 3 - corner_sz), g_col, 2, cv2.LINE_AA)

    # Bottom status bar
    bot_text = "ZONE: CONSTRUCTION DECK | AI PPE-CSPNet COMPLIANCE ARMED"
    cv2.putText(canvas, bot_text, (12, h - 14), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (140, 160, 180), 1, cv2.LINE_AA)

    return canvas


def draw_bounding_boxes(img: np.ndarray, detections: List[Dict[str, Any]], show_scores: bool = True) -> np.ndarray:
    """
    Renders PPE detections with clean high-visibility bounding boxes 
    matching the user reference design:
    - Green boxes: 'helmet 0.94', 'vest 0.91', 'gloves 0.88'
    - Red boxes: 'ALERT: NO_HELMET 0.92', 'ALERT: NO_GLOVES 0.85'
    """
    canvas = img.copy()
    h, w = canvas.shape[:2]
    for det in detections:
        box = det['box']
        c_name = str(det.get('class_name', 'object')).lower()
        score = float(det.get('score', 1.0))

        x1, y1 = max(0, int(box[0])), max(0, int(box[1]))
        x2, y2 = min(w - 1, int(box[2])), min(h - 1, int(box[3]))
        box_w = x2 - x1
        box_h = y2 - y1

        if box_w <= 4 or box_h <= 4:
            continue

        if "no_" in c_name:
            color = (60, 60, 255)  # Alert Red
            label = f"ALERT: {c_name.upper()}"
            if show_scores:
                label += f" {score:.2f}"
        else:
            color = CLASS_COLORS.get(c_name, (0, 255, 136))
            label = f"{c_name}"
            if show_scores:
                label += f" {score:.2f}"

        # 2px solid clean bounding box border
        cv2.rectangle(canvas, (x1, y1), (x2, y2), color, 2, cv2.LINE_AA)

        # Label badge directly on or above box
        if label:
            font = cv2.FONT_HERSHEY_SIMPLEX
            font_scale = 0.44
            font_thick = 1
            (lw, lh), baseline = cv2.getTextSize(label, font, font_scale, font_thick)
            
            # Position header badge
            badge_y1 = max(0, y1 - lh - 8)
            badge_y2 = y1
            badge_x2 = min(w - 1, x1 + lw + 12)

            # Solid filled background header banner matching color
            cv2.rectangle(canvas, (x1, badge_y1), (badge_x2, badge_y2), color, -1)
            # Crisp white text
            cv2.putText(canvas, label, (x1 + 6, y1 - 4), font, font_scale, (255, 255, 255), font_thick, cv2.LINE_AA)

    return canvas


def draw_compliance_overlay(
    img: np.ndarray, 
    compliance_results: List[Dict[str, Any]],
    color_safe: tuple = None,
    color_warn: tuple = None,
    color_danger: tuple = None
) -> np.ndarray:
    """Renders worker-level cyber compliance badges."""
    canvas = img.copy()
    c_safe = color_safe if color_safe is not None else (0, 255, 136)
    c_warn = color_warn if color_warn is not None else (30, 140, 255)
    c_danger = color_danger if color_danger is not None else (60, 60, 255)

    for worker in compliance_results:
        box = worker['box']
        status = worker['status']
        w_id = worker['worker_id']

        if status == "COMPLIANT":
            color = c_safe
            tag = f"[SAFE] WORKER #{w_id} - COMPLIANT"
        elif "CRITICAL" in status:
            color = c_danger
            tag = f"[DANGER] WORKER #{w_id}: {status.replace('CRITICAL: ', '')}"
        else:
            color = c_warn
            tag = f"[WARN] WORKER #{w_id}: {status.replace('VIOLATION: ', '')}"

        draw_hud_box(canvas, int(box[0]), int(box[1]), int(box[2]), int(box[3]), color, tag, thickness=2)
    return canvas


def generate_offline_screen(
    url: str = "http://192.168.0.101:8080/video", 
    reason: str = "Searching for IP camera broadcasting on port 8080...", 
    frame_num: int = 0,
    cam_title: str = "CAM-01 [LIVE STREAM SEARCH]"
) -> np.ndarray:
    """
    Renders an animated high-tech tactical surveillance waiting HUD directly inside 
    the video preview window when an IP camera stream is awaiting connection.
    Provides real-time feedback, moving radar scanline, and step-by-step instructions.
    """
    h, w = 360, 640
    canvas = np.zeros((h, w, 3), dtype=np.uint8)
    canvas[:] = (18, 14, 10)  # Dark cyber obsidian base

    # Subtle tactical grid lines
    grid_col = (28, 22, 16)
    for x in range(0, w, 32):
        cv2.line(canvas, (x, 0), (x, h), grid_col, 1)
    for y in range(0, h, 32):
        cv2.line(canvas, (0, y), (w, y), grid_col, 1)

    # Animated radar scanline with glowing gradient trail
    scan_y = (frame_num * 5) % (h + 30) - 15
    for dy in range(8):
        trail_y = scan_y - dy
        if 0 <= trail_y < h:
            alpha = (8 - dy) / 8.0
            scan_col = (int(255 * alpha * 0.9), int(180 * alpha * 0.7), int(30 * alpha * 0.3))
            cv2.line(canvas, (0, trail_y), (w, trail_y), scan_col, 1)

    # Radar reticle in center
    cx, cy = w // 2, 175
    cv2.circle(canvas, (cx, cy), 85, (45, 35, 25), 1, cv2.LINE_AA)
    cv2.circle(canvas, (cx, cy), 130, (35, 28, 20), 1, cv2.LINE_AA)
    cv2.line(canvas, (cx - 150, cy), (cx - 95, cy), (45, 35, 25), 1)
    cv2.line(canvas, (cx + 95, cy), (cx + 150, cy), (45, 35, 25), 1)
    cv2.line(canvas, (cx, cy - 100), (cx, cy - 90), (45, 35, 25), 1)
    cv2.line(canvas, (cx, cy + 90), (cx, cy + 100), (45, 35, 25), 1)

    # Top Telemetry Header
    rec_col = (0, 70, 255) if (frame_num // 12) % 2 == 0 else (0, 165, 255)
    cv2.circle(canvas, (20, 22), 5, rec_col, -1)
    cv2.putText(canvas, f"{cam_title}", (32, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.44, (0, 215, 255), 1, cv2.LINE_AA)

    curr_time = time.strftime("%H:%M:%S")
    sub_text = f"RADAR ACTIVE | {curr_time}"
    (sw, _), _ = cv2.getTextSize(sub_text, cv2.FONT_HERSHEY_SIMPLEX, 0.40, 1)
    cv2.putText(canvas, sub_text, (w - sw - 18, 26), cv2.FONT_HERSHEY_SIMPLEX, 0.40, (148, 163, 184), 1, cv2.LINE_AA)

    # Outer border frame
    cv2.rectangle(canvas, (2, 2), (w - 3, h - 3), (50, 40, 30), 1)

    # Center Tactical Status Card
    bx1, by1, bx2, by2 = 36, 46, w - 36, h - 42
    cv2.rectangle(canvas, (bx1, by1), (bx2, by2), (24, 18, 14), -1)
    cv2.rectangle(canvas, (bx1, by1), (bx2, by2), (70, 55, 40), 1)

    # Cyber corner brackets for card
    c_sz = 14
    for pt in [(bx1, by1, 1, 1), (bx2, by1, -1, 1), (bx1, by2, 1, -1), (bx2, by2, -1, -1)]:
        px, py, dx, dy = pt
        cv2.line(canvas, (px, py), (px + dx * c_sz, py), (0, 200, 255), 2)
        cv2.line(canvas, (px, py), (px, py + dy * c_sz), (0, 200, 255), 2)

    # Card Title Banner
    head_txt = "[ SURVEILLANCE RADAR: AWAITING LIVE IP CAMERA FEED ]"
    cv2.putText(canvas, head_txt, (bx1 + 16, by1 + 26), cv2.FONT_HERSHEY_SIMPLEX, 0.46, (0, 230, 255), 1, cv2.LINE_AA)

    # Target URL Line
    cv2.putText(canvas, "TARGET ENDPOINT:", (bx1 + 16, by1 + 54), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (148, 163, 184), 1, cv2.LINE_AA)
    url_disp = str(url)[:54]
    cv2.rectangle(canvas, (bx1 + 155, by1 + 40), (bx2 - 16, by1 + 60), (38, 28, 20), -1)
    cv2.putText(canvas, url_disp, (bx1 + 162, by1 + 54), cv2.FONT_HERSHEY_SIMPLEX, 0.40, (0, 255, 200), 1, cv2.LINE_AA)

    # Real-Time Diagnostic Reason
    status_disp = f"DIAGNOSTIC: {reason[:62]}"
    cv2.putText(canvas, status_disp, (bx1 + 16, by1 + 82), cv2.FONT_HERSHEY_SIMPLEX, 0.38, (0, 190, 255), 1, cv2.LINE_AA)

    # Step-by-Step Instructions Checklist
    cv2.putText(canvas, "QUICK SETUP TO ACTIVATE STREAM:", (bx1 + 16, by1 + 112), cv2.FONT_HERSHEY_SIMPLEX, 0.40, (255, 255, 255), 1, cv2.LINE_AA)
    
    chk_steps = [
        ("1. Open 'IP Webcam' application on your smartphone", (220, 220, 220)),
        ("2. Scroll down to bottom and tap 'Start server'", (0, 255, 136)),
        ("3. Confirm phone is on same Wi-Fi network (192.168.0.x)", (220, 220, 220)),
        ("-> Live feed will auto-lock at 60 FPS once broadcasting begins", (0, 215, 255))
    ]
    
    for i, (step_txt, col) in enumerate(chk_steps):
        s_y = by1 + 138 + (i * 22)
        cv2.putText(canvas, step_txt, (bx1 + 24, s_y), cv2.FONT_HERSHEY_SIMPLEX, 0.38, col, 1, cv2.LINE_AA)

    # Bottom tip banner
    tip_txt = "TIP: Click 'Laptop Webcam' below to test live camera feed right now"
    cv2.putText(canvas, tip_txt, (bx1 + 16, h - 22), cv2.FONT_HERSHEY_SIMPLEX, 0.37, (0, 255, 136), 1, cv2.LINE_AA)

    return canvas

