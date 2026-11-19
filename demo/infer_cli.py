"""
Command-Line Interface (CLI) PPE Compliance Detector
Enterprise PPE Industrial Application

Usage:
    python demo/infer_cli.py --source data/splits/test_frontal/images/test_front_0000.jpg
    python demo/infer_cli.py --source data/splits/test_overhead/images/test_overhead_0000.jpg --viewpoint overhead
"""

import os
import sys
import argparse
import cv2
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

from src.model import PPEDetector
from src.compliance_engine import ComplianceEngine
from src.visualizer import draw_bounding_boxes, draw_compliance_overlay


def run_inference(
    source_path: str, 
    weights_path: str = None, 
    viewpoint: str = "frontal", 
    output_path: str = None,
    conf_thresh: float = 0.35
):
    print("=" * 70)
    print("PPE COMPLIANCE DETECTOR - CLI INFERENCE")
    print(f"Input Source: {source_path}")
    print(f"Camera Viewpoint: {viewpoint.upper()}")
    print("=" * 70)

    if not os.path.exists(source_path):
        print(f"[ERROR] Source image not found at {source_path}")
        return

    img = cv2.imread(source_path)
    if img is None:
        print(f"[ERROR] Could not read image at {source_path}")
        return

    # Load Detector
    detector = PPEDetector(model_path=weights_path, conf_threshold=conf_thresh)
    
    # Run Detections
    detections = detector.predict(img)
    print(f"Detected {len(detections)} raw PPE/person bounding boxes.")

    # Run Compliance Engine
    compliance_engine = ComplianceEngine()
    workers = compliance_engine.associate_and_assess(detections, img_w=img.shape[1], img_h=img.shape[0])

    print("\n--- WORKER COMPLIANCE AUDIT ---")
    if len(workers) == 0:
        print("No workers detected in this frame.")
    else:
        for w in workers:
            w_id = w['worker_id']
            status = w['status']
            h_status = "OK" if w['helmet_ok'] else "MISSING"
            v_status = "OK" if w['vest_ok'] else "MISSING"
            print(f"Worker #{w_id}: [{status}] | Helmet: {h_status} | Vest: {v_status}")

    # Draw Overlays
    annotated = draw_bounding_boxes(img, detections, show_scores=True)
    final_output = draw_compliance_overlay(annotated, workers)

    # Add camera tag
    cv2.putText(final_output, f"VIEWPOINT: {viewpoint.upper()} | PPE AUDIT", (20, img.shape[0] - 25),
                cv2.FONT_HERSHEY_SIMPLEX, 0.65, (255, 255, 255), 2, cv2.LINE_AA)

    # Save output
    if output_path is None:
        src_p = Path(source_path)
        output_path = str(PROJECT_ROOT / "reports" / "generated" / f"annotated_{src_p.stem}.jpg")

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    cv2.imwrite(output_path, final_output)
    print(f"\n[OUTPUT SAVED] Result saved to: {output_path}")
    print("=" * 70)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run PPE Compliance detection CLI.")
    parser.add_argument("--source", type=str, required=True, help="Path to input image.")
    parser.add_argument("--weights", type=str, default=None, help="Path to trained weights .pt")
    parser.add_argument("--viewpoint", type=str, default="frontal", choices=["frontal", "overhead", "side", "far"], help="Camera viewpoint.")
    parser.add_argument("--output", type=str, default=None, help="Output image destination.")
    parser.add_argument("--conf", type=float, default=0.35, help="Confidence threshold.")
    args = parser.parse_args()

    run_inference(args.source, args.weights, args.viewpoint, args.output, args.conf)
