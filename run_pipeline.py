"""
Automated Pipeline Orchestrator: PPE Viewpoint Detector
Enterprise AI Surveillance & PPE Compliance Pipeline

Runs the complete end-to-end workflow:
1. Data Generation & Multi-Viewpoint Partitioning
2. Benchmark Evaluation across Camera Viewpoints & Distances
3. Cross-Viewpoint mAP-Drop Report & Visualization Chart Generation
4. Sample Inference Demonstration
"""

import os
import sys
import subprocess
import time
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
PYTHON = sys.executable


def print_step(num: int, title: str):
    print("\n" + "=" * 80)
    print(f"STEP {num}: {title.upper()}")
    print("=" * 80)


def main():
    start_time = time.time()
    print("*" * 80)
    print("PPE-COMPLIANCE DETECTOR ACROSS CAMERA VIEWPOINTS")
    print("Enterprise Industrial Safety Computer Vision — Project Pipeline")
    print("*" * 80)

    # 1. Dataset Generation & Viewpoint Partitioning
    print_step(1, "Generating & Partitioning Cross-Viewpoint Dataset")
    data_script = PROJECT_ROOT / "data" / "dataset_downloader.py"
    subprocess.run([PYTHON, str(data_script), "--num_train", "80", "--num_val", "20", "--num_test", "30"], check=True)

    # 2. Cross-Viewpoint Generalization Benchmark
    print_step(2, "Running Cross-Viewpoint Generalization Benchmark")
    eval_script = PROJECT_ROOT / "src" / "evaluate_viewpoints.py"
    subprocess.run([PYTHON, str(eval_script)], check=True)

    # 3. mAP-Drop Report & Chart Generation
    print_step(3, "Generating Formal mAP-Drop Deliverable Report & Charts")
    report_script = PROJECT_ROOT / "reports" / "cross_viewpoint_map_drop.py"
    subprocess.run([PYTHON, str(report_script)], check=True)

    # 4. Sample CLI Inference Demonstration
    print_step(4, "Running Sample CLI Inference on Overhead Viewpoint")
    sample_img = PROJECT_ROOT / "data" / "splits" / "test_overhead" / "images" / "test_overhead_0000.jpg"
    if sample_img.exists():
        infer_script = PROJECT_ROOT / "demo" / "infer_cli.py"
        subprocess.run([PYTHON, str(infer_script), "--source", str(sample_img), "--viewpoint", "overhead"], check=True)

    elapsed = time.time() - start_time
    print("\n" + "*" * 80)
    print(f"PIPELINE COMPLETED SUCCESSFULLY in {elapsed:.1f} seconds!")
    print(f"Outputs generated in: {PROJECT_ROOT / 'reports' / 'generated'}")
    print("To launch the interactive web dashboard:")
    print("   streamlit run demo/app.py")
    print("*" * 80)


if __name__ == "__main__":
    main()
