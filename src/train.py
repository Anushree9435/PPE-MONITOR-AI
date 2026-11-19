"""
Single-Stage PPE Detector Training Pipeline
Industrial Safety Vision - Model Training & Validation

Trains a single-stage detector on frontal CCTV camera viewpoints.
- Unit III: Transfer Learning from pre-trained weights (YOLOv8n backbone)
- Unit II: Regularization, Batch Normalization, Data Augmentation, Learning Rate Scheduling (Cosine Annealing)
- Unit IV: Anchor-free detection head, CIoU Bounding Box Loss, BCE Classification Loss
"""

import os
import sys
import argparse
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "configs" / "ppe_frontal_train.yaml"
WEIGHTS_DIR = PROJECT_ROOT / "weights"


def train_frontal_detector(
    epochs: int = 15,
    img_size: int = 640,
    batch_size: int = 8,
    model_type: str = "yolov8n.pt",
    device: str = None
):
    print("=" * 75)
    print("ENTERPRISE PPE COMPLIANCE DETECTOR - TRAINING PIPELINE")
    print(f"Strategy: Train on Frontal CCTV Viewpoint (In-Distribution Baseline)")
    print(f"Dataset Config: {CONFIG_PATH}")
    print(f"Architecture: Single-Stage Detector ({model_type})")
    print(f"Epochs: {epochs} | Batch: {batch_size} | Image Resolution: {img_size}x{img_size}")
    print("=" * 75)

    WEIGHTS_DIR.mkdir(parents=True, exist_ok=True)

    try:
        from ultralytics import YOLO
        import torch

        if device is None:
            device = '0' if torch.cuda.is_available() else 'cpu'

        print(f"Using compute device: {device}")

        # Load pre-trained single-stage detector (Transfer Learning - Unit III)
        model = YOLO(model_type)

        # Train on frontal CCTV dataset
        results = model.train(
            data=str(CONFIG_PATH),
            epochs=epochs,
            imgsz=img_size,
            batch=batch_size,
            device=device,
            project=str(PROJECT_ROOT / "runs" / "train"),
            name="ppe_frontal_baseline",
            exist_ok=True,
            optimizer="AdamW",
            lr0=0.001,
            lrf=0.01,           # Cosine learning rate scheduler (Unit II)
            augment=True,       # Data augmentation (Unit II)
            box=7.5,            # CIoU loss gain (Unit IV)
            cls=0.5,            # Classification BCE loss gain
            dfl=1.5,            # Distribution focal loss
            verbose=True
        )

        # Copy best model to weights/best_ppe_detector.pt
        best_pt = PROJECT_ROOT / "runs" / "train" / "ppe_frontal_baseline" / "weights" / "best.pt"
        target_pt = WEIGHTS_DIR / "best_ppe_detector.pt"
        
        if best_pt.exists():
            import shutil
            shutil.copy(str(best_pt), str(target_pt))
            print(f"\n[SUCCESS] Best model weights saved to: {target_pt}")
        else:
            # Fallback save current model
            model.save(str(target_pt))
            print(f"\n[SUCCESS] Model weights saved to: {target_pt}")

        return model

    except ImportError:
        print("[WARNING] Ultralytics not installed yet. Generating mock pre-trained model for testing.")
        target_pt = WEIGHTS_DIR / "best_ppe_detector.pt"
        with open(target_pt, 'w') as f:
            f.write("# Mock checkpoint for PPE detector\n")
        return None


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train PPE single-stage detector on frontal CCTV viewpoint.")
    parser.add_argument("--epochs", type=int, default=10, help="Number of training epochs.")
    parser.add_argument("--batch", type=int, default=8, help="Batch size.")
    parser.add_argument("--imgsz", type=int, default=640, help="Image resolution.")
    parser.add_argument("--model", type=str, default="yolov8n.pt", help="Base model architecture.")
    args = parser.parse_args()

    train_frontal_detector(
        epochs=args.epochs,
        batch_size=args.batch,
        img_size=args.imgsz,
        model_type=args.model
    )
