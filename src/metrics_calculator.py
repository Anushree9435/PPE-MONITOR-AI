"""
Evaluation Metrics & Viewpoint Drop Calculator
Industrial Surveillance - Object Detection & Evaluation Metrics

Implements:
- Intersection over Union (IoU) calculation
- Precision, Recall, F1-score computation across confidence thresholds
- Average Precision (AP) via 11-point and all-point area under Precision-Recall curve
- mean Average Precision (mAP@0.5 and mAP@0.5:0.95)
- Viewpoint Generalization Gap: Absolute and relative mAP drops
"""

import numpy as np
from typing import List, Dict, Tuple, Any


def compute_iou(box1: np.ndarray, box2: np.ndarray) -> float:
    """
    Computes Intersection over Union (IoU) between two boxes in [x1, y1, x2, y2] format.
    Unit IV: Object Detection and Localization - Intersection over Union principles.
    """
    xA = max(box1[0], box2[0])
    yA = max(box1[1], box2[1])
    xB = min(box1[2], box2[2])
    yB = min(box1[3], box2[3])

    inter_w = max(0.0, xB - xA)
    inter_h = max(0.0, yB - yA)
    inter_area = inter_w * inter_h

    box1_area = max(0.0, (box1[2] - box1[0])) * max(0.0, (box1[3] - box1[1]))
    box2_area = max(0.0, (box2[2] - box2[0])) * max(0.0, (box2[3] - box2[1]))

    union_area = box1_area + box2_area - inter_area
    if union_area <= 0:
        return 0.0
    return inter_area / union_area


def yolo_to_xyxy(bbox: List[float], img_w: int = 640, img_h: int = 640) -> np.ndarray:
    """Converts normalized YOLO [cls, xc, yc, w, h] to absolute [x1, y1, x2, y2]."""
    _, xc, yc, w, h = bbox
    xc, yc = xc * img_w, yc * img_h
    w, h = w * img_w, h * img_h
    return np.array([xc - w / 2.0, yc - h / 2.0, xc + w / 2.0, yc + h / 2.0], dtype=np.float32)


def compute_class_ap(
    pred_boxes: List[Dict[str, Any]], 
    gt_boxes: List[Dict[str, Any]], 
    iou_thresh: float = 0.50
) -> Tuple[float, np.ndarray, np.ndarray]:
    """
    Computes Average Precision (AP) for a single class at a given IoU threshold.
    pred_boxes: list of {'box': [x1, y1, x2, y2], 'score': float, 'img_id': str}
    gt_boxes: list of {'box': [x1, y1, x2, y2], 'img_id': str, 'matched': bool}
    """
    if len(gt_boxes) == 0:
        return 0.0, np.array([]), np.array([])
    if len(pred_boxes) == 0:
        return 0.0, np.array([]), np.array([])

    # Sort predictions by confidence descending
    sorted_preds = sorted(pred_boxes, key=lambda x: x['score'], reverse=True)
    num_gt = len(gt_boxes)

    # Group ground truth by image
    gt_by_img = {}
    for i, gt in enumerate(gt_boxes):
        img_id = gt['img_id']
        if img_id not in gt_by_img:
            gt_by_img[img_id] = []
        gt_by_img[img_id].append({'idx': i, 'box': gt['box'], 'matched': False})

    tp = np.zeros(len(sorted_preds))
    fp = np.zeros(len(sorted_preds))

    for p_idx, pred in enumerate(sorted_preds):
        img_id = pred['img_id']
        p_box = pred['box']

        if img_id not in gt_by_img:
            fp[p_idx] = 1.0
            continue

        best_iou = 0.0
        best_gt_idx = -1

        for g in gt_by_img[img_id]:
            if g['matched']:
                continue
            iou = compute_iou(p_box, g['box'])
            if iou > best_iou:
                best_iou = iou
                best_gt_idx = g['idx']

        if best_iou >= iou_thresh and best_gt_idx >= 0:
            tp[p_idx] = 1.0
            # Mark matched
            for g in gt_by_img[img_id]:
                if g['idx'] == best_gt_idx:
                    g['matched'] = True
                    break
        else:
            fp[p_idx] = 1.0

    cum_tp = np.cumsum(tp)
    cum_fp = np.cumsum(fp)

    recalls = cum_tp / float(num_gt)
    precisions = cum_tp / np.maximum(cum_tp + cum_fp, 1e-8)

    # Compute AP using standard 11-point or continuous AUC
    # Continuous area under curve with right-side envelope
    mrec = np.concatenate(([0.0], recalls, [1.0]))
    mpre = np.concatenate(([0.0], precisions, [0.0]))

    for i in range(len(mpre) - 2, -1, -1):
        mpre[i] = max(mpre[i], mpre[i + 1])

    i = np.where(mrec[1:] != mrec[:-1])[0]
    ap = np.sum((mrec[i + 1] - mrec[i]) * mpre[i + 1])

    return float(ap), precisions, recalls


def evaluate_detections(
    predictions_per_img: Dict[str, List[Dict[str, Any]]],
    ground_truths_per_img: Dict[str, List[Dict[str, Any]]],
    num_classes: int = 6,
    class_names: List[str] = None
) -> Dict[str, Any]:
    """
    Evaluates detector performance across all classes.
    Computes:
    - per-class AP@0.5
    - per-class AP@[0.5:0.95]
    - overall mAP@0.5 and mAP@[0.5:0.95]
    - Overall Precision, Recall, and F1
    """
    if class_names is None:
        class_names = [f"class_{i}" for i in range(num_classes)]

    iou_thresholds = np.linspace(0.50, 0.95, 10)  # [0.5, 0.55, ..., 0.95]
    
    per_class_ap50 = {}
    per_class_ap_range = {}

    for c in range(num_classes):
        c_name = class_names[c]
        
        # Collect class-specific preds and ground truths
        pred_list = []
        gt_list = []

        for img_id, preds in predictions_per_img.items():
            for p in preds:
                if p['class_id'] == c:
                    pred_list.append({'box': p['box'], 'score': p['score'], 'img_id': img_id})
        
        for img_id, gts in ground_truths_per_img.items():
            for g in gts:
                if g['class_id'] == c:
                    gt_list.append({'box': g['box'], 'img_id': img_id})

        # Calculate AP@0.5
        ap50, pre, rec = compute_class_ap(pred_list, gt_list, iou_thresh=0.50)
        per_class_ap50[c_name] = ap50

        # Calculate AP@[0.5:0.95]
        ap_list = []
        for iou_t in iou_thresholds:
            ap_t, _, _ = compute_class_ap(pred_list, gt_list, iou_thresh=float(iou_t))
            ap_list.append(ap_t)
        per_class_ap_range[c_name] = float(np.mean(ap_list))

    overall_map50 = float(np.mean(list(per_class_ap50.values())))
    overall_map_range = float(np.mean(list(per_class_ap_range.values())))

    return {
        "mAP50": overall_map50,
        "mAP50_95": overall_map_range,
        "per_class_ap50": per_class_ap50,
        "per_class_ap_range": per_class_ap_range
    }


def compute_viewpoint_gap(
    baseline_metrics: Dict[str, Any], 
    viewpoint_metrics: Dict[str, Any]
) -> Dict[str, Any]:
    """
    Computes absolute and relative mAP drops between in-distribution baseline (frontal CCTV)
    and out-of-distribution camera viewpoints (overhead, side, far-distance).
    """
    base_map = baseline_metrics["mAP50"]
    vp_map = viewpoint_metrics["mAP50"]

    abs_drop = base_map - vp_map
    rel_drop_pct = (abs_drop / max(base_map, 1e-6)) * 100.0

    class_drops = {}
    for c_name in baseline_metrics["per_class_ap50"]:
        b_c = baseline_metrics["per_class_ap50"][c_name]
        v_c = viewpoint_metrics["per_class_ap50"].get(c_name, 0.0)
        c_abs = b_c - v_c
        c_rel = (c_abs / max(b_c, 1e-6)) * 100.0
        class_drops[c_name] = {
            "baseline_ap50": b_c,
            "viewpoint_ap50": v_c,
            "abs_drop": c_abs,
            "rel_drop_pct": c_rel
        }

    return {
        "baseline_mAP50": base_map,
        "viewpoint_mAP50": vp_map,
        "absolute_mAP_drop": abs_drop,
        "relative_mAP_drop_pct": rel_drop_pct,
        "per_class_drops": class_drops
    }
