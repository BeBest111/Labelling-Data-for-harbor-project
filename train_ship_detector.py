#!/usr/bin/env python3
"""
train_ship_detector.py

Train a YOLOv8 model on the auto-labeled ship detection dataset.
Run this after label_images.py has created the dataset.

Usage:
    python train_ship_detector.py
    python train_ship_detector.py --epochs 200 --imgsz 1280 --model yolov8m.pt
"""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Train YOLOv8 ship detector")
    parser.add_argument("--data", type=Path, default=Path("./dataset/data.yaml"), help="Path to data.yaml")
    parser.add_argument("--model", default="yolov8n.pt", help="YOLOv8 model size (yolov8n/s/m/l/x.pt)")
    parser.add_argument("--epochs", type=int, default=100, help="Number of training epochs")
    parser.add_argument("--imgsz", type=int, default=640, help="Image size for training")
    parser.add_argument("--batch", type=int, default=-1, help="Batch size (-1 for auto)")
    parser.add_argument("--device", default="", help="Device to train on (0, 1, cpu, etc.)")
    parser.add_argument("--name", default="ship_detector", help="Experiment name")
    args = parser.parse_args()

    if not args.data.exists():
        print(f"❌ Error: {args.data} not found!")
        print("   Please run label_images.py first to create the dataset.")
        return

    try:
        from ultralytics import YOLO
    except ImportError:
        print("❌ Error: ultralytics not installed")
        print("   Install with: pip install ultralytics")
        return

    print("🚢 Training Ship Detector")
    print("=" * 50)
    print(f"Model: {args.model}")
    print(f"Data: {args.data}")
    print(f"Epochs: {args.epochs}")
    print(f"Image size: {args.imgsz}")
    print(f"Batch size: {args.batch}")
    print(f"Device: {args.device or 'auto'}")
    print("=" * 50)
    print()

    # Load model
    model = YOLO(args.model)

    # Train
    results = model.train(
        data=str(args.data),
        epochs=args.epochs,
        imgsz=args.imgsz,
        batch=args.batch,
        device=args.device,
        name=args.name,
        patience=20,
        save=True,
        plots=True
    )

    print()
    print("✅ Training complete!")
    print(f"📊 Results saved to: runs/detect/{args.name}")
    print(f"🎯 Best weights: runs/detect/{args.name}/weights/best.pt")
    print()
    print("Next steps:")
    print(f"  1. Validate: yolo val model=runs/detect/{args.name}/weights/best.pt data={args.data}")
    print(f"  2. Predict: yolo predict model=runs/detect/{args.name}/weights/best.pt source=path/to/image.jpg")
    print(f"  3. Export: yolo export model=runs/detect/{args.name}/weights/best.pt format=onnx")


if __name__ == "__main__":
    main()
