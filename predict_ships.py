#!/usr/bin/env python3
"""
predict_ships.py

Run inference on images using trained ship detector model.

Usage:
    python predict_ships.py --source path/to/image.jpg
    python predict_ships.py --source ./images --save --conf 0.5
"""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Run ship detection inference")
    parser.add_argument("--model", type=Path, default=Path("./runs/detect/ship_detector/weights/best.pt"),
                        help="Path to trained model weights")
    parser.add_argument("--source", required=True, help="Image file, folder, or video to run inference on")
    parser.add_argument("--conf", type=float, default=0.25, help="Confidence threshold")
    parser.add_argument("--iou", type=float, default=0.45, help="NMS IoU threshold")
    parser.add_argument("--imgsz", type=int, default=640, help="Inference image size")
    parser.add_argument("--save", action="store_true", help="Save results to runs/detect/predict")
    parser.add_argument("--show", action="store_true", help="Show results (GUI required)")
    parser.add_argument("--device", default="", help="Device to run on (0, cpu, etc.)")
    args = parser.parse_args()

    if not args.model.exists():
        print(f"❌ Error: Model not found at {args.model}")
        print("   Please train a model first using train_ship_detector.py")
        print("   Or specify a different model with --model")
        return

    try:
        from ultralytics import YOLO
    except ImportError:
        print("❌ Error: ultralytics not installed")
        print("   Install with: pip install ultralytics")
        return

    print("🚢 Ship Detection Inference")
    print("=" * 50)
    print(f"Model: {args.model}")
    print(f"Source: {args.source}")
    print(f"Confidence: {args.conf}")
    print(f"Image size: {args.imgsz}")
    print("=" * 50)
    print()

    # Load model
    model = YOLO(str(args.model))

    # Run inference
    results = model.predict(
        source=args.source,
        conf=args.conf,
        iou=args.iou,
        imgsz=args.imgsz,
        save=args.save,
        show=args.show,
        device=args.device,
    )

    # Print results
    print()
    print(f"✅ Processed {len(results)} image(s)")
    
    if args.save:
        print(f"📁 Results saved to: runs/detect/predict")
    
    # Print class counts
    class_counts = {}
    for r in results:
        if r.boxes is not None and len(r.boxes) > 0:
            for cls in r.boxes.cls:
                cls_name = r.names[int(cls)]
                class_counts[cls_name] = class_counts.get(cls_name, 0) + 1
    
    if class_counts:
        print()
        print("📊 Detected ships:")
        for cls_name, count in sorted(class_counts.items()):
            print(f"   {cls_name}: {count}")
    else:
        print("   No ships detected")


if __name__ == "__main__":
    main()
