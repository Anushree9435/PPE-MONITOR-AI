"""
Synthetic Viewpoint & Distance Transformation Engine
Industrial Viewpoint Perspective Simulation Module

Implements 3D camera projection simulation using homography transforms,
perspective warping, foreshortening, and resolution scaling.
Transforms frontal CCTV images and their corresponding YOLO bounding boxes
into overhead (top-down), side-angled, and far-distance camera viewpoints.
"""

import cv2
import numpy as np
from typing import List, Tuple, Dict, Any


def yolo_to_corners(bbox: List[float], img_w: int, img_h: int) -> np.ndarray:
    """
    Converts normalized YOLO bbox [cls, x_c, y_c, w, h] to 4 corner points [[x, y], ...].
    """
    cls_id, xc, yc, w, h = bbox
    xc, yc = xc * img_w, yc * img_h
    w, h = w * img_w, h * img_h

    x1 = xc - w / 2.0
    y1 = yc - h / 2.0
    x2 = xc + w / 2.0
    y2 = yc + h / 2.0

    return np.array([
        [x1, y1],  # top-left
        [x2, y1],  # top-right
        [x2, y2],  # bottom-right
        [x1, y2]   # bottom-left
    ], dtype=np.float32)


def corners_to_yolo(corners: np.ndarray, cls_id: int, img_w: int, img_h: int) -> List[float]:
    """
    Converts 4 transformed corner points back to bounding box [cls, x_c, y_c, w, h] normalized.
    Clamps values to image boundaries [0, 1].
    """
    x_min = np.clip(np.min(corners[:, 0]), 0, img_w)
    x_max = np.clip(np.max(corners[:, 0]), 0, img_w)
    y_min = np.clip(np.min(corners[:, 1]), 0, img_h)
    y_max = np.clip(np.max(corners[:, 1]), 0, img_h)

    w = (x_max - x_min) / float(img_w)
    h = (y_max - y_min) / float(img_h)
    xc = (x_min + x_max) / (2.0 * float(img_w))
    yc = (y_min + y_max) / (2.0 * float(img_h))

    # Reject degenerate or out-of-frame boxes
    if w < 0.005 or h < 0.005:
        return None

    return [int(cls_id), float(xc), float(yc), float(w), float(h)]


def warp_boxes(boxes: List[List[float]], H: np.ndarray, img_w: int, img_h: int) -> List[List[float]]:
    """
    Applies homography matrix H to all YOLO bounding boxes.
    """
    transformed_boxes = []
    for box in boxes:
        cls_id = int(box[0])
        corners = yolo_to_corners(box, img_w, img_h)  # shape (4, 2)
        
        # Homogeneous coordinates
        ones = np.ones((4, 1), dtype=np.float32)
        corners_hom = np.hstack([corners, ones])  # shape (4, 3)
        
        # Warp: x' = H * x
        warped_hom = (H @ corners_hom.T).T  # shape (4, 3)
        # Normalize by scale factor w
        warped_hom[:, 0] /= (warped_hom[:, 2] + 1e-8)
        warped_hom[:, 1] /= (warped_hom[:, 2] + 1e-8)
        warped_corners = warped_hom[:, :2]

        new_box = corners_to_yolo(warped_corners, cls_id, img_w, img_h)
        if new_box is not None:
            transformed_boxes.append(new_box)

    return transformed_boxes


def simulate_overhead_view(img: np.ndarray, boxes: List[List[float]], tilt_strength: float = 0.55) -> Tuple[np.ndarray, List[List[float]]]:
    """
    Simulates high ceiling / overhead CCTV camera (65° to 85° pitch).
    Causes strong top-down perspective vanishing, vertical foreshortening, and aspect-ratio collapse.
    """
    h, w = img.shape[:2]
    
    # Define source quad
    src_pts = np.float32([
        [0, 0],
        [w, 0],
        [w, h],
        [0, h]
    ])

    # Overhead transformation: high-angle ceiling camera looking steeply downward
    # Full-frame edge-to-edge projection with 0% grey void borders
    spread = 0.14 * tilt_strength
    compress_y = 0.08 * tilt_strength
    src_pts = np.float32([
        [w * spread, h * compress_y],
        [w * (1.0 - spread), h * compress_y],
        [w * (1.0 + spread * 0.7), h * (1.0 - compress_y * 0.4)],
        [-w * spread * 0.7, h * (1.0 - compress_y * 0.4)]
    ])
    dst_pts = np.float32([
        [0, 0],
        [w, 0],
        [w, h],
        [0, h]
    ])

    H = cv2.getPerspectiveTransform(src_pts, dst_pts)
    warped_img = cv2.warpPerspective(img, H, (w, h), borderMode=cv2.BORDER_REPLICATE)
    warped_boxes = warp_boxes(boxes, H, w, h)

    return warped_img, warped_boxes


def simulate_side_angled_view(img: np.ndarray, boxes: List[List[float]], yaw_direction: str = 'right') -> Tuple[np.ndarray, List[List[float]]]:
    """
    Simulates oblique side-wall mounted CCTV camera (45° - 60° azimuth angle).
    Causes trapezoidal lateral distortion, self-occlusion, and skewed bounding boxes.
    """
    h, w = img.shape[:2]
    
    src_pts = np.float32([
        [0, 0],
        [w, 0],
        [w, h],
        [0, h]
    ])

    if yaw_direction == 'right':
        # Looking from right wall
        dst_pts = np.float32([
            [w * 0.15, h * 0.10],
            [w * 0.95, 0],
            [w * 0.95, h],
            [w * 0.15, h * 0.90]
        ])
    else:
        # Looking from left wall
        dst_pts = np.float32([
            [0, 0],
            [w * 0.85, h * 0.10],
            [w * 0.85, h * 0.90],
            [0, h]
        ])

    H = cv2.getPerspectiveTransform(src_pts, dst_pts)
    warped_img = cv2.warpPerspective(img, H, (w, h), borderMode=cv2.BORDER_REPLICATE)
    warped_boxes = warp_boxes(boxes, H, w, h)

    return warped_img, warped_boxes


def simulate_far_distance_view(img: np.ndarray, boxes: List[List[float]], scale_factor: float = 0.28) -> Tuple[np.ndarray, List[List[float]]]:
    """
    Simulates long-range CCTV surveillance (distance 30m - 50m).
    Applies severe spatial resolution degradation, optical downsampling, bilinear resampling,
    and background expansion. Tests the detector's capability on small objects (Unit IV receptive fields).
    """
    h, w = img.shape[:2]
    
    # Canvas with construction site noise / gray tones
    canvas = np.ones((h, w, 3), dtype=np.uint8) * 110
    # Add subtle structural textures
    cv2.line(canvas, (0, int(h * 0.65)), (w, int(h * 0.65)), (80, 85, 90), 3)

    new_w = max(int(w * scale_factor), 32)
    new_h = max(int(h * scale_factor), 32)

    # Downscale and apply mild blur simulating optical dispersion at distance
    downscaled = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_AREA)
    downscaled = cv2.GaussianBlur(downscaled, (3, 3), 0.8)

    # Place in center-right or ground plane of canvas
    x_offset = int((w - new_w) * 0.5)
    y_offset = int((h - new_h) * 0.55)

    canvas[y_offset:y_offset + new_h, x_offset:x_offset + new_w] = downscaled

    # Transform bounding boxes
    transformed_boxes = []
    for b in boxes:
        cls_id, xc, yc, bw, bh = b
        # original absolute coords
        abs_xc = xc * w
        abs_yc = yc * h
        abs_bw = bw * w
        abs_bh = bh * h

        # mapped coords
        new_abs_xc = x_offset + abs_xc * scale_factor
        new_abs_yc = y_offset + abs_yc * scale_factor
        new_abs_bw = abs_bw * scale_factor
        new_abs_bh = abs_bh * scale_factor

        # Normalized to canvas
        norm_xc = new_abs_xc / float(w)
        norm_yc = new_abs_yc / float(h)
        norm_bw = new_abs_bw / float(w)
        norm_bh = new_abs_bh / float(h)

        if norm_bw >= 0.003 and norm_bh >= 0.003:
            transformed_boxes.append([int(cls_id), norm_xc, norm_yc, norm_bw, norm_bh])

    return canvas, transformed_boxes
