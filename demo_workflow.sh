#!/bin/bash
# demo_workflow.sh - Complete workflow demonstration

echo "🚢 Ship Detection with Autodistill - Complete Workflow Demo"
echo "============================================================"
echo ""
echo "This script demonstrates the complete workflow:"
echo "  1. Setup environment"
echo "  2. Auto-label images"
echo "  3. Train YOLOv8 model"
echo "  4. Run inference"
echo ""

# Check if images exist
if [ ! -d "images" ] || [ -z "$(ls -A images 2>/dev/null)" ]; then
    echo "❌ Error: No images found in images/ folder"
    echo ""
    echo "Please add ship images to the images/ folder first:"
    echo "  mkdir -p images"
    echo "  cp /path/to/your/ship/images/* images/"
    exit 1
fi

echo "📸 Found $(ls images | wc -l) file(s) in images/ folder"
echo ""

# Setup
echo "Step 1: Setup environment"
echo "-------------------------"
if [ ! -d ".venv" ]; then
    python3 -m venv .venv
fi
source .venv/bin/activate
pip install -q --upgrade pip
pip install -q -r requirements.txt
echo "✅ Environment ready"
echo ""

# Auto-label
echo "Step 2: Auto-label images"
echo "-------------------------"
python label_images.py
echo "✅ Labeling complete"
echo ""

# Check if dataset was created
if [ ! -f "dataset/data.yaml" ]; then
    echo "❌ Error: Dataset not created. Please check the labeling step."
    exit 1
fi

# Train
echo "Step 3: Train YOLOv8 model"
echo "--------------------------"
read -p "Start training? (y/N) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    python train_ship_detector.py --epochs 50 --imgsz 640
    echo "✅ Training complete"
else
    echo "⏭️  Skipping training"
fi
echo ""

# Inference
echo "Step 4: Run inference"
echo "---------------------"
if [ -f "runs/detect/ship_detector/weights/best.pt" ]; then
    read -p "Run inference on test images? (y/N) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        python predict_ships.py --source dataset/valid/images --save --conf 0.25
        echo "✅ Inference complete"
        echo "📁 Check results in: runs/detect/predict"
    else
        echo "⏭️  Skipping inference"
    fi
else
    echo "⏭️  No trained model found, skipping inference"
    echo "   Run train_ship_detector.py first"
fi

echo ""
echo "============================================================"
echo "🎉 Demo complete!"
echo ""
echo "Summary of outputs:"
echo "  📁 dataset/          - Auto-labeled dataset"
echo "  📁 runs/detect/      - Training and inference results"
echo "  🎯 best.pt           - Trained model weights"
echo ""
echo "Next steps:"
echo "  • Review dataset: ls -R dataset/"
echo "  • Check training metrics: tensorboard --logdir runs/detect"
echo "  • Export model: yolo export model=runs/detect/ship_detector/weights/best.pt format=onnx"
