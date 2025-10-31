#!/bin/bash
# quick_test.sh - Test nhanh với 5 ảnh đầu tiên

echo "🧪 Quick Test - Auto-labeling 5 ảnh mẫu"
echo "========================================="
echo ""

# Create test folder
mkdir -p test_images
mkdir -p test_output

# Copy first 5 images
echo "📋 Copying 5 test images..."
ls images/*.jpg | head -5 | while read img; do
    cp "$img" test_images/
done

echo "✓ Copied $(ls test_images | wc -l) images"
echo ""

# Show images
echo "📸 Test images:"
ls -1 test_images/
echo ""

# Install check
if [ ! -d ".venv" ]; then
    echo "⚠️  Virtual environment not found. Please run:"
    echo "   python3 -m venv .venv"
    echo "   source .venv/bin/activate"
    echo "   pip install -r requirements.txt"
    exit 1
fi

echo "💡 To test auto-labeling on these 5 images, run:"
echo ""
echo "   source .venv/bin/activate"
echo "   python label_images.py --input test_images --output test_output"
echo ""
echo "Or install manually first:"
echo "   pip install autodistill autodistill-grounding-dino autodistill-yolov8"
