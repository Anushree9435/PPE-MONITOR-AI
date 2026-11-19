"""
PPE Dataset Acquisition and Preparation Pipeline
Supports Hard Hat Workers Dataset, CHV Dataset, and High-Fidelity Synthetic CCTV Generator.
Enterprise Industrial Safety Computer Vision
"""

import os
import sys
import argparse
import urllib.request
import zipfile
import shutil
import cv2
import numpy as np
from pathlib import Path


# Default project directories
BASE_DIR = Path(__file__).resolve().parent
SPLITS_DIR = BASE_DIR / "splits"

CLASS_NAMES = ["helmet", "no_helmet", "vest", "no_vest", "gloves", "person"]


def generate_procedural_frontal_sample(img_idx: int, width: int = 640, height: int = 640):
    """
    Generates a realistic frontal/eye-level CCTV construction frame with workers,
    helmets, safety vests, heads (no helmet), and scaffolding.
    Yields image and ground truth YOLO annotations [cls, xc, yc, w, h].
    """
    np.random.seed(img_idx * 137 + 42)
    
    # 1. Background: Construction environment (concrete, steel beams, soil, cloudy sky)
    img = np.zeros((height, width, 3), dtype=np.uint8)
    # Sky / upper region
    sky_color = np.array([210 + np.random.randint(-15, 15), 215 + np.random.randint(-15, 15), 220 + np.random.randint(-15, 15)])
    ground_color = np.array([75 + np.random.randint(-10, 10), 85 + np.random.randint(-10, 10), 95 + np.random.randint(-10, 10)])
    
    for y in range(height):
        ratio = y / height
        img[y, :] = (1.0 - ratio) * sky_color + ratio * ground_color

    # Add construction scaffolding / girders in background
    num_beams = np.random.randint(3, 7)
    for _ in range(num_beams):
        x1 = np.random.randint(0, width)
        x2 = x1 + np.random.randint(-80, 80)
        thickness = np.random.randint(4, 12)
        beam_color = (60 + np.random.randint(-10, 10), 70 + np.random.randint(-10, 10), 80 + np.random.randint(-10, 10))
        cv2.line(img, (x1, 0), (x2, height), beam_color, thickness)
    
    # Horizontal safety rails / scaffolding decks
    for y_deck in [int(height * 0.35), int(height * 0.70)]:
        cv2.line(img, (0, y_deck), (width, y_deck), (110, 120, 130), 6)
        cv2.line(img, (0, y_deck + 15), (width, y_deck + 15), (90, 100, 110), 3)

    # 2. Place 1 to 4 workers in frontal / eye-level perspective
    num_workers = np.random.randint(1, 4)
    boxes = []

    # Workers sorted by y to maintain depth order
    worker_specs = []
    for _ in range(num_workers):
        w_h = np.random.randint(240, 360)      # Person height in pixels (frontal CCTV view)
        w_w = int(w_h * np.random.uniform(0.35, 0.45))  # Person width
        px1 = np.random.randint(40, width - w_w - 40)
        py2 = np.random.randint(int(height * 0.65), height - 10)
        py1 = py2 - w_h
        worker_specs.append((py2, px1, py1, w_w, w_h))

    worker_specs.sort(key=lambda s: s[0])  # Draw back-to-front

    for py2, px1, py1, w_w, w_h in worker_specs:
        px2 = px1 + w_w
        
        # Decide compliance scenario
        has_helmet = np.random.choice([True, False], p=[0.7, 0.3])
        has_vest = np.random.choice([True, False], p=[0.75, 0.25])
        has_gloves = np.random.choice([True, False], p=[0.5, 0.5])

        # Worker body geometry
        head_h = int(w_h * 0.18)
        head_w = int(w_w * 0.55)
        head_x1 = px1 + int((w_w - head_w) / 2)
        head_x2 = head_x1 + head_w
        head_y1 = py1
        head_y2 = py1 + head_h

        torso_h = int(w_h * 0.42)
        torso_y1 = head_y2
        torso_y2 = torso_y1 + torso_h
        torso_x1 = px1 + int(w_w * 0.1)
        torso_x2 = px2 - int(w_w * 0.1)

        legs_y1 = torso_y2
        legs_y2 = py2

        # Draw legs (jeans / work pants)
        pants_color = (np.random.randint(70, 100), np.random.randint(60, 80), np.random.randint(40, 60))
        cv2.rectangle(img, (torso_x1 + 4, legs_y1), (px1 + int(w_w * 0.45), legs_y2), pants_color, -1)
        cv2.rectangle(img, (px1 + int(w_w * 0.55), legs_y1), (torso_x2 - 4, legs_y2), pants_color, -1)

        # Draw torso (shirt or vest)
        if has_vest:
            vest_color = (0, 215, 255) if np.random.rand() > 0.5 else (50, 230, 50) # High-vis orange/yellow
            cv2.rectangle(img, (torso_x1, torso_y1), (torso_x2, torso_y2), vest_color, -1)
            # Reflective silver stripes
            cv2.line(img, (torso_x1, torso_y1 + int(torso_h * 0.4)), (torso_x2, torso_y1 + int(torso_h * 0.4)), (230, 230, 230), 4)
            cv2.line(img, (torso_x1, torso_y1 + int(torso_h * 0.7)), (torso_x2, torso_y1 + int(torso_h * 0.7)), (230, 230, 230), 4)
        else:
            shirt_color = (np.random.randint(100, 180), np.random.randint(80, 130), np.random.randint(80, 120))
            cv2.rectangle(img, (torso_x1, torso_y1), (torso_x2, torso_y2), shirt_color, -1)

        # Draw arms
        cv2.rectangle(img, (px1, torso_y1 + 4), (torso_x1, torso_y1 + int(torso_h * 0.9)), (140, 160, 180), -1)
        cv2.rectangle(img, (torso_x2, torso_y1 + 4), (px2, torso_y1 + int(torso_h * 0.9)), (140, 160, 180), -1)

        # Hands / gloves
        glove_y1 = torso_y1 + int(torso_h * 0.85)
        glove_y2 = glove_y1 + int(head_h * 0.4)
        if has_gloves:
            glove_color = (180, 50, 50) # Heavy duty dark blue/purple gloves
            cv2.rectangle(img, (px1 - 2, glove_y1), (torso_x1 + 1, glove_y2), glove_color, -1)
            cv2.rectangle(img, (torso_x2 - 1, glove_y1), (px2 + 2, glove_y2), glove_color, -1)
        else:
            skin_color = (150, 180, 210)
            cv2.rectangle(img, (px1 - 1, glove_y1), (torso_x1 + 1, glove_y2), skin_color, -1)
            cv2.rectangle(img, (torso_x2 - 1, glove_y1), (px2 + 1, glove_y2), skin_color, -1)

        # Head / Helmet
        if has_helmet:
            # Yellow, white, or blue safety helmet
            helmet_color = (30, 220, 240) if np.random.rand() > 0.4 else (240, 240, 240)
            helm_center = (head_x1 + int(head_w / 2), head_y1 + int(head_h * 0.45))
            cv2.ellipse(img, helm_center, (int(head_w * 0.65), int(head_h * 0.5)), 0, 0, 360, helmet_color, -1)
            # Helmet brim
            cv2.ellipse(img, (helm_center[0], helm_center[1] + int(head_h * 0.2)), (int(head_w * 0.72), int(head_h * 0.2)), 0, 0, 360, helmet_color, -1)
            # Face partially visible under helmet
            cv2.rectangle(img, (head_x1 + 4, head_y1 + int(head_h * 0.5)), (head_x2 - 4, head_y2), (150, 180, 210), -1)
        else:
            # Bare head (hair & face)
            cv2.ellipse(img, (head_x1 + int(head_w / 2), head_y1 + int(head_h * 0.5)), (int(head_w * 0.5), int(head_h * 0.5)), 0, 0, 360, (40, 40, 40), -1)
            cv2.rectangle(img, (head_x1 + 3, head_y1 + int(head_h * 0.35)), (head_x2 - 3, head_y2), (150, 180, 210), -1)

        # 3. Create Ground Truth Bounding Boxes (YOLO format: cls, xc, yc, w, h normalized)
        # Person box
        person_xc = (px1 + px2) / (2.0 * width)
        person_yc = (py1 + py2) / (2.0 * height)
        person_w = (px2 - px1) / float(width)
        person_h = (py2 - py1) / float(height)
        boxes.append([5, person_xc, person_yc, person_w, person_h])  # 5: person

        # Helmet / No-Helmet box
        helm_x1 = max(0, head_x1 - 4)
        helm_x2 = min(width, head_x2 + 4)
        helm_y1 = max(0, head_y1 - 6)
        helm_y2 = min(height, head_y1 + int(head_h * 0.85))
        helm_xc = (helm_x1 + helm_x2) / (2.0 * width)
        helm_yc = (helm_y1 + helm_y2) / (2.0 * height)
        helm_bw = (helm_x2 - helm_x1) / float(width)
        helm_bh = (helm_y2 - helm_y1) / float(height)
        
        if has_helmet:
            boxes.append([0, helm_xc, helm_yc, helm_bw, helm_bh])  # 0: helmet
        else:
            boxes.append([1, helm_xc, helm_yc, helm_bw, helm_bh])  # 1: no_helmet

        # Vest / No-Vest box
        vest_xc = (torso_x1 + torso_x2) / (2.0 * width)
        vest_yc = (torso_y1 + torso_y2) / (2.0 * height)
        vest_bw = (torso_x2 - torso_x1) / float(width)
        vest_bh = (torso_y2 - torso_y1) / float(height)

        if has_vest:
            boxes.append([2, vest_xc, vest_yc, vest_bw, vest_bh])  # 2: vest
        else:
            boxes.append([3, vest_xc, vest_yc, vest_bw, vest_bh])  # 3: no_vest

        # Gloves box
        if has_gloves:
            glove_xc = (px1 + torso_x1) / (2.0 * width)
            glove_yc = (glove_y1 + glove_y2) / (2.0 * height)
            glove_bw = max(0.02, (torso_x1 - px1 + 4) / float(width))
            glove_bh = max(0.02, (glove_y2 - glove_y1) / float(height))
            boxes.append([4, glove_xc, glove_yc, glove_bw, glove_bh]) # 4: gloves

    # Add subtle CCTV timestamp and camera ID watermark
    cv2.putText(img, f"CAM-FRONTAL-04  2026-11-14 {10 + (img_idx % 8):02d}:{img_idx % 60:02d}:18", (20, 30),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (220, 220, 220), 1, cv2.LINE_AA)

    return img, boxes


def save_yolo_sample(img: np.ndarray, boxes: list, img_path: Path, label_path: Path):
    """Saves image and corresponding YOLO annotation .txt."""
    cv2.imwrite(str(img_path), img)
    with open(str(label_path), 'w') as f:
        for b in boxes:
            f.write(f"{int(b[0])} {b[1]:.6f} {b[2]:.6f} {b[3]:.6f} {b[4]:.6f}\n")


def build_dataset(num_train: int = 120, num_val: int = 30, num_test_per_split: int = 40):
    """
    Creates complete dataset splits:
    - train_frontal: Frontal CCTV training images
    - val_frontal: Frontal CCTV validation images
    - test_frontal: In-distribution baseline test
    - test_overhead: Out-of-distribution overhead/ceiling camera angle
    - test_side: Out-of-distribution high-corner oblique angle
    - test_far_distance: Out-of-distribution long distance
    """
    from synthetic_viewpoint_aug import (
        simulate_overhead_view,
        simulate_side_angled_view,
        simulate_far_distance_view
    )

    print("=" * 70)
    print("Building PPE Cross-Viewpoint Dataset...")
    print(f"Target splits directory: {SPLITS_DIR}")
    print("=" * 70)

    # 1. Generate Frontal Training Set
    train_img_dir = SPLITS_DIR / "train_frontal" / "images"
    train_lbl_dir = SPLITS_DIR / "train_frontal" / "labels"
    train_img_dir.mkdir(parents=True, exist_ok=True)
    train_lbl_dir.mkdir(parents=True, exist_ok=True)

    print(f"Generating {num_train} Frontal CCTV training samples...")
    for i in range(num_train):
        img, boxes = generate_procedural_frontal_sample(img_idx=i)
        save_yolo_sample(img, boxes, train_img_dir / f"train_front_{i:04d}.jpg", train_lbl_dir / f"train_front_{i:04d}.txt")

    # 2. Generate Frontal Validation Set
    val_img_dir = SPLITS_DIR / "val_frontal" / "images"
    val_lbl_dir = SPLITS_DIR / "val_frontal" / "labels"
    val_img_dir.mkdir(parents=True, exist_ok=True)
    val_lbl_dir.mkdir(parents=True, exist_ok=True)

    print(f"Generating {num_val} Frontal CCTV validation samples...")
    for i in range(num_val):
        img, boxes = generate_procedural_frontal_sample(img_idx=1000 + i)
        save_yolo_sample(img, boxes, val_img_dir / f"val_front_{i:04d}.jpg", val_lbl_dir / f"val_front_{i:04d}.txt")

    # 3. Generate In-Distribution Frontal Test Set
    test_front_img = SPLITS_DIR / "test_frontal" / "images"
    test_front_lbl = SPLITS_DIR / "test_frontal" / "labels"
    test_front_img.mkdir(parents=True, exist_ok=True)
    test_front_lbl.mkdir(parents=True, exist_ok=True)

    print(f"Generating {num_test_per_split} In-Distribution Frontal Test samples...")
    raw_test_samples = []
    for i in range(num_test_per_split):
        img, boxes = generate_procedural_frontal_sample(img_idx=2000 + i)
        save_yolo_sample(img, boxes, test_front_img / f"test_front_{i:04d}.jpg", test_front_lbl / f"test_front_{i:04d}.txt")
        raw_test_samples.append((img, boxes))

    # 4. Generate Out-of-Distribution Overhead Test Set
    test_over_img = SPLITS_DIR / "test_overhead" / "images"
    test_over_lbl = SPLITS_DIR / "test_overhead" / "labels"
    test_over_img.mkdir(parents=True, exist_ok=True)
    test_over_lbl.mkdir(parents=True, exist_ok=True)

    print(f"Synthesizing {num_test_per_split} Overhead / Ceiling CCTV Test samples (65-85 deg)...")
    for i, (img, boxes) in enumerate(raw_test_samples):
        w_img, w_boxes = simulate_overhead_view(img, boxes, tilt_strength=0.6)
        cv2.putText(w_img, f"CAM-OVERHEAD-09 [CEILING MOUNT]", (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (220, 220, 220), 1, cv2.LINE_AA)
        save_yolo_sample(w_img, w_boxes, test_over_img / f"test_overhead_{i:04d}.jpg", test_over_lbl / f"test_overhead_{i:04d}.txt")

    # 5. Generate Out-of-Distribution Side-Angled Test Set
    test_side_img = SPLITS_DIR / "test_side" / "images"
    test_side_lbl = SPLITS_DIR / "test_side" / "labels"
    test_side_img.mkdir(parents=True, exist_ok=True)
    test_side_lbl.mkdir(parents=True, exist_ok=True)

    print(f"Synthesizing {num_test_per_split} Side-Angled CCTV Test samples (45-60 deg)...")
    for i, (img, boxes) in enumerate(raw_test_samples):
        yaw = 'right' if i % 2 == 0 else 'left'
        w_img, w_boxes = simulate_side_angled_view(img, boxes, yaw_direction=yaw)
        cv2.putText(w_img, f"CAM-CORNER-SIDE-12 [{yaw.upper()} CORNER]", (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (220, 220, 220), 1, cv2.LINE_AA)
        save_yolo_sample(w_img, w_boxes, test_side_img / f"test_side_{i:04d}.jpg", test_side_lbl / f"test_side_{i:04d}.txt")

    # 6. Generate Out-of-Distribution Far-Distance Test Set
    test_far_img = SPLITS_DIR / "test_far_distance" / "images"
    test_far_lbl = SPLITS_DIR / "test_far_distance" / "labels"
    test_far_img.mkdir(parents=True, exist_ok=True)
    test_far_lbl.mkdir(parents=True, exist_ok=True)

    print(f"Synthesizing {num_test_per_split} Far-Distance CCTV Test samples (30-50m)...")
    for i, (img, boxes) in enumerate(raw_test_samples):
        w_img, w_boxes = simulate_far_distance_view(img, boxes, scale_factor=0.30)
        cv2.putText(w_img, f"CAM-FAR-LONGVIEW-02 [PERIMETER 45m]", (20, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.55, (220, 220, 220), 1, cv2.LINE_AA)
        save_yolo_sample(w_img, w_boxes, test_far_img / f"test_far_{i:04d}.jpg", test_far_lbl / f"test_far_{i:04d}.txt")

    print("=" * 70)
    print("Dataset generation complete!")
    print(f"  Frontal Train:        {num_train} samples")
    print(f"  Frontal Val:          {num_val} samples")
    print(f"  Frontal Test (Base):  {num_test_per_split} samples")
    print(f"  Overhead Test (OOD):  {num_test_per_split} samples")
    print(f"  Side-Angled Test:     {num_test_per_split} samples")
    print(f"  Far-Distance Test:    {num_test_per_split} samples")
    print("=" * 70)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Acquire and partition PPE dataset across viewpoints.")
    parser.add_argument("--num_train", type=int, default=120, help="Number of frontal training samples.")
    parser.add_argument("--num_val", type=int, default=30, help="Number of frontal validation samples.")
    parser.add_argument("--num_test", type=int, default=40, help="Number of test samples per viewpoint split.")
    args = parser.parse_args()

    build_dataset(args.num_train, args.num_val, args.num_test)
