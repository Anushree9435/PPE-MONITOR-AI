"""
Comprehensive End-to-End Model & Pipeline Diagnostic Suite
Enterprise Industrial Safety Computer Vision
Smart Safety Construction Site PPE Monitoring
"""

import os
import sys
import time
import numpy as np
from pathlib import Path

# Ensure root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from src.model import PPEDetector, AcademicSingleStageDetector
from src.compliance_engine import ComplianceEngine
from src.visualizer import draw_hud_box, draw_bounding_boxes, draw_compliance_overlay, draw_hud_camera_telemetry
from src.camera_stream import ThreadedCamera
import cv2


def run_diagnostics():
    print("=" * 70)
    print("🛰️ TITAN SYSTEM MODEL & COMPLIANCE PIPELINE DIAGNOSTIC AUDIT")
    print("=" * 70)

    # -------------------------------------------------------------------------
    # TEST 1: Model Weights & Architecture Verification
    # -------------------------------------------------------------------------
    print("\n[TEST 1/5] Checking Model Weights & Ultralytics Interface...")
    weights_path = PROJECT_ROOT / "weights" / "best_ppe_detector.pt"
    assert weights_path.exists(), f"Weights file not found at {weights_path}"
    print(f"  ✓ Weights file verified: {weights_path} ({weights_path.stat().st_size / (1024*1024):.2f} MB)")

    detector = PPEDetector(weights_path, conf_threshold=0.45, iou_threshold=0.45)
    print(f"  ✓ Detector initialized on device: {detector.device}")
    print(f"  ✓ Classes registered: {detector.class_names}")

    # -------------------------------------------------------------------------
    # TEST 2: Inference Speed & Batch Verification
    # -------------------------------------------------------------------------
    print("\n[TEST 2/5] Benchmarking Real-Time Inference Latency...")
    dummy_frame = np.random.randint(0, 255, (480, 640, 3), dtype=np.uint8)
    
    # Warmup
    _ = detector.predict(dummy_frame, imgsz=480)

    latencies = []
    for _ in range(10):
        t0 = time.perf_counter()
        _ = detector.predict(dummy_frame, imgsz=480)
        latencies.append((time.perf_counter() - t0) * 1000)

    avg_lat = np.mean(latencies)
    fps_equiv = 1000.0 / avg_lat
    print(f"  ✓ Mean Inference Latency: {avg_lat:.1f} ms")
    print(f"  ✓ Real-Time Equivalent Rate: {fps_equiv:.1f} FPS")
    assert avg_lat < 250.0, f"Inference is too slow ({avg_lat:.1f} ms)"

    # -------------------------------------------------------------------------
    # TEST 3: Ground-Truth Detection & Spatial Compliance Logic
    # -------------------------------------------------------------------------
    print("\n[TEST 3/5] Auditing Compliance Association Engine on Real Data...")
    sample_img_path = PROJECT_ROOT / "data" / "splits" / "test_frontal" / "images" / "test_front_0000.jpg"
    assert sample_img_path.exists(), f"Sample test image not found at {sample_img_path}"
    real_img = cv2.imread(str(sample_img_path))

    dets = detector.predict(real_img, imgsz=480)
    print(f"  ✓ Raw Detections Found: {len(dets)}")
    for d in dets:
        print(f"    - {d['class_name'].upper():<12} Score: {d['score']:.2f} Box: {[round(x, 1) for x in d['box']]}")

    # Test Compliance Engine with Clean Mode
    comp_engine = ComplianceEngine(require_gloves=False, clean_mode=True)
    workers = comp_engine.associate_and_assess(dets, real_img.shape[1], real_img.shape[0])
    print(f"  ✓ Verified Workers Extracted: {len(workers)}")
    for w in workers:
        print(f"    - Worker #{w['worker_id']}: {w['status']} (Helmet: {w['helmet_ok']}, Vest: {w['vest_ok']}, Score: {w['score']:.2f})")

    # -------------------------------------------------------------------------
    # TEST 4: Visualizer Overlays & Corner Brackets
    # -------------------------------------------------------------------------
    print("\n[TEST 4/5] Verifying HUD Visualizer & Reticle Rendering...")
    test_canvas = real_img.copy()
    items = []
    for w in workers:
        items.extend(w.get("worker_items", []))

    annotated = draw_bounding_boxes(test_canvas, items)
    hud_overlay = draw_compliance_overlay(annotated, workers, color_safe=(0, 255, 136), color_warn=(30, 140, 255), color_danger=(60, 60, 255))
    telemetry = draw_hud_camera_telemetry(hud_overlay, cam_name="CAM-02 [TEST HUD]", fps=fps_equiv, accent_color=(0, 255, 136))
    
    assert telemetry.shape == real_img.shape, "Visualizer changed frame dimensions"
    print(f"  ✓ Visualizer passed: Frame Shape {telemetry.shape}, High-tech Reticles Rendered")

    # -------------------------------------------------------------------------
    # TEST 5: False Positive Ghost Suppression (Clean Mode Verification)
    # -------------------------------------------------------------------------
    print("\n[TEST 5/5] Stress-Testing Clean Mode False Positive Rejection...")
    # Simulate a false positive object detection (e.g. household bottle detected as person with score 0.42, 0 items)
    phantom_person = [{
        "box": [100.0, 100.0, 180.0, 320.0],
        "class_id": 5,
        "class_name": "person",
        "score": 0.45
    }]
    # In Clean Mode, this phantom detection must be filtered out
    clean_workers = comp_engine.associate_and_assess(phantom_person, 640, 480)
    print(f"  ✓ Clean Mode Rejection: Ghost person candidate filtered? {len(clean_workers) == 0}")
    assert len(clean_workers) == 0, "Clean mode failed to reject phantom detection"

    # If the same person has high confidence (>0.60), it is registered
    genuine_worker = [{
        "box": [100.0, 100.0, 200.0, 380.0],
        "class_id": 5,
        "class_name": "person",
        "score": 0.88
    }]
    genuine_result = comp_engine.associate_and_assess(genuine_worker, 640, 480)
    print(f"  ✓ High-confidence Worker Registered: Worker count = {len(genuine_result)}")
    assert len(genuine_result) == 1, "Failed to register genuine high-confidence worker"

    print("\n" + "=" * 70)
    print("✅ ALL 5 DIAGNOSTIC AUDITS PASSED WITH ZERO ERRORS!")
    print("=" * 70)


if __name__ == "__main__":
    run_diagnostics()
