#!/bin/bash
# quickstart.sh - Script nhanh để setup và chạy auto-labeling

set -e

echo "🚢 Autodistill Ship Detection - Quick Start"
echo "============================================"
echo ""

# Check if venv exists
if [ ! -d ".venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv .venv
fi

echo "🔧 Activating virtual environment..."
source .venv/bin/activate

echo "📥 Installing dependencies..."
pip install -q --upgrade pip
pip install -q -r requirements.txt

echo ""
echo "✅ Setup complete!"
echo ""
echo "📁 Checking images folder..."
if [ ! -d "images" ]; then
    echo "⚠️  Creating images/ folder..."
    mkdir -p images
    echo "   Please add your ship images to the 'images/' folder"
    echo "   Then run: python label_images.py"
    exit 0
fi

# Count images
IMG_COUNT=$(find images -type f \( -iname "*.jpg" -o -iname "*.jpeg" -o -iname "*.png" \) | wc -l)
echo "   Found $IMG_COUNT image(s) in images/"

if [ "$IMG_COUNT" -eq 0 ]; then
    echo "⚠️  No images found. Please add ship images to the 'images/' folder"
    echo "   Then run: python label_images.py"
    exit 0
fi

echo ""
echo "🚀 Starting auto-labeling..."
echo "   Using ontology: ship_ontology.json"
echo "   Output: ./dataset"
echo ""

python label_images.py

echo ""
echo "✅ Done! Check the ./dataset folder for results"
echo ""
echo "Next steps:"
echo "  1. Review the labeled images in ./dataset/train and ./dataset/valid"
echo "  2. Train YOLOv8: yolo task=detect mode=train model=yolov8n.pt data=./dataset/data.yaml epochs=100"
echo "  3. Or use the train_ship_detector.py script"
