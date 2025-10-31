#!/bin/bash
# START_HERE.sh - Your first script to run!

cat << 'EOF'
╔════════════════════════════════════════════════════════════════════╗
║                                                                    ║
║     🚢  SHIP DETECTION WITH AUTODISTILL - AUTO LABELING  🚢       ║
║                                                                    ║
║  Tự động gán nhãn (auto-labeling) cho 1,007 ảnh tàu thuyền       ║
║                                                                    ║
╚════════════════════════════════════════════════════════════════════╝

📊 Your Dataset:
   • Location: ./images/
   • Images: 1,007 ship images (005994.jpg - 007000.jpg)
   • Format: JPG

🎯 Target Classes (5 ship types):
   0. cargo_carrier   (tàu chở hàng)
   1. container_ship  (tàu container)
   2. fishing_boat    (tàu đánh cá)
   3. ore_carrier     (tàu chở quặng)
   4. passenger_ship  (tàu chở khách)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

🚀 QUICK START - Choose your path:

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Option A: ONE-COMMAND AUTO SETUP (Recommended) ⭐

   Run this ONE command to setup and auto-label everything:

   ./quickstart.sh

   This will:
   ✓ Create virtual environment
   ✓ Install all dependencies (autodistill, YOLOv8, etc.)
   ✓ Auto-label all 1,007 images
   ✓ Create dataset/ folder with YOLO format labels

   Time: 15-30 min (GPU) or 3-6 hours (CPU)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Option B: STEP-BY-STEP (More control)

   Step 1: Setup environment
   ─────────────────────────
   python -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt

   Step 2: Auto-label images
   ─────────────────────────
   python label_images.py

   Step 3: (Optional) Train YOLOv8
   ───────────────────────────────
   python train_ship_detector.py --epochs 100

   Step 4: (Optional) Run inference
   ────────────────────────────────
   python predict_ships.py --source path/to/test-image.jpg --save

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Option C: FULL DEMO (Interactive)

   Run complete pipeline with prompts:

   ./demo_workflow.sh

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📚 Documentation:

   • README.md              - Main guide (Vietnamese)
   • PROJECT_SUMMARY.md     - Complete overview
   • ONTOLOGY_EXAMPLES.md   - Custom ontology guide

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

⚠️  IMPORTANT NOTES:

   • GPU highly recommended (15-30 min vs 3-6 hours on CPU)
   • Internet required (downloads base models ~1-2 GB)
   • Disk space: ~5 GB for models + dataset
   • First run takes longer (downloading models)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💡 TIP: Start with Option A (./quickstart.sh) - it's the easiest!

EOF

echo ""
read -p "Press Enter to start quickstart.sh or Ctrl+C to exit..."
./quickstart.sh
