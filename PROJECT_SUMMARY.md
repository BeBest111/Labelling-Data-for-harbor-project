# 🚢 Ship Detection with Autodistill - Project Summary

## Overview
Complete auto-labeling and training pipeline for ship detection using Autodistill and YOLOv8.

**Status**: ✅ Ready to run  
**Images**: 1,007 ship images in `images/` folder  
**Classes**: 5 ship types (cargo carrier, container ship, fishing boat, ore carrier, passenger ship)

---

## 📁 Project Structure

```
/home/tien/gan_nhan/
├── images/                    # 1,007 ship images (005994.jpg - 007000.jpg)
├── ship_ontology.json         # 5-class ship detection ontology
├── requirements.txt           # Python dependencies
├── label_images.py            # Auto-labeling script
├── train_ship_detector.py     # Training script
├── predict_ships.py           # Inference script
├── quickstart.sh              # One-command setup & run
├── demo_workflow.sh           # Full pipeline demo
├── README.md                  # Main documentation (Vietnamese)
└── ONTOLOGY_EXAMPLES.md       # Custom ontology guide
```

---

## 🚀 Quick Start (3 Commands)

```bash
# 1. Setup and auto-label (takes time, downloads models)
./quickstart.sh

# 2. Train YOLOv8 (optional: skip if you just want labels)
python train_ship_detector.py --epochs 100

# 3. Run inference
python predict_ships.py --source ./test-image.jpg --save
```

---

## 📊 Ship Classes (Ontology)

The ontology maps prompts to class labels for 5 ship types:

| Prompt          | Class Label      | Description            |
|----------------|------------------|------------------------|
| cargo carrier  | cargo_carrier    | General cargo ships    |
| container ship | container_ship   | Container vessels      |
| fishing boat   | fishing_boat     | Fishing vessels        |
| ore carrier    | ore_carrier      | Ore/bulk carriers      |
| passenger ship | passenger_ship   | Cruise/ferry ships     |

---

## 🔧 What Each Script Does

### `quickstart.sh` ⭐ (Recommended for first run)
- Creates virtual environment
- Installs all dependencies
- Checks for images
- Runs auto-labeling automatically

### `label_images.py`
- Loads ship_ontology.json
- Uses Grounding DINO to detect ships
- Creates YOLOv8-format dataset in `./dataset/`
- Splits into train/valid sets

### `train_ship_detector.py`
- Trains YOLOv8 on auto-labeled dataset
- Saves model to `runs/detect/ship_detector/`
- Creates plots and metrics

### `predict_ships.py`
- Runs inference with trained model
- Visualizes detections
- Counts ship types

### `demo_workflow.sh`
- Runs complete pipeline end-to-end
- Interactive prompts for each step

---

## 💾 Expected Outputs

After running the pipeline:

```
gan_nhan/
├── dataset/
│   ├── train/
│   │   ├── images/       # Auto-labeled training images
│   │   └── labels/       # YOLO format labels (.txt)
│   ├── valid/
│   │   ├── images/       # Validation images
│   │   └── labels/       # Validation labels
│   └── data.yaml         # Dataset config for YOLOv8
│
└── runs/
    └── detect/
        ├── ship_detector/
        │   ├── weights/
        │   │   ├── best.pt    # Best model weights
        │   │   └── last.pt    # Last epoch weights
        │   ├── results.png    # Training curves
        │   └── confusion_matrix.png
        └── predict/
            └── *.jpg          # Inference results with boxes
```

---

## ⚡ Performance Tips

### For Labeling (autodistill)
- **GPU highly recommended** (Grounding DINO is slow on CPU)
- Estimated time with 1,007 images:
  - GPU (RTX 3090): ~15-30 minutes
  - CPU: ~3-6 hours
- Consider running on a subset first: `python label_images.py --input ./images_subset`

### For Training (YOLOv8)
- **GPU recommended** but CPU works
- Model size options:
  - `yolov8n.pt` (nano): Fast, smaller accuracy (~6MB)
  - `yolov8s.pt` (small): Balanced (~25MB) ⭐ recommended
  - `yolov8m.pt` (medium): Better accuracy (~50MB)
  - `yolov8l.pt` (large): High accuracy (~88MB)
  - `yolov8x.pt` (xlarge): Best accuracy (~136MB)

---

## 🎯 Common Workflows

### Workflow 1: Just get auto-labels (no training)
```bash
./quickstart.sh
# Output: dataset/ folder with YOLO labels
```

### Workflow 2: Complete pipeline
```bash
./quickstart.sh
python train_ship_detector.py --epochs 100
python predict_ships.py --source ./new-ship-image.jpg --save
```

### Workflow 3: Use different base model
```bash
pip install autodistill-grounded-sam  # More accurate but slower
python label_images.py --base grounded_sam
```

### Workflow 4: Custom ontology
Edit `ship_ontology.json` or create new file:
```bash
python label_images.py --ontology-file my_custom_ontology.json
```

---

## 🐛 Troubleshooting

### Issue: "autodistill command not found"
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### Issue: PyTorch model download fails
```bash
rm -rf ~/.cache/autodistill/
python label_images.py  # Re-run to download fresh
```

### Issue: Out of memory (GPU)
- Reduce batch size: `--batch 8` or `--batch 4`
- Use smaller model: `--model yolov8n.pt`
- Use CPU: `--device cpu`

### Issue: Low labeling accuracy
- Try different base model: `--base grounded_sam`
- Refine prompts in `ship_ontology.json`
- Add more specific prompts for ambiguous cases

---

## 📚 Next Steps

1. **Review labels**: Check `dataset/train/` and `dataset/valid/` visually
2. **Fine-tune ontology**: Adjust prompts if needed, re-run labeling
3. **Train model**: Start with 50-100 epochs, check metrics
4. **Evaluate**: Use `yolo val` to get mAP scores
5. **Deploy**: Export to ONNX/TensorRT for production

---

## 📖 Documentation Links

- [Autodistill Docs](https://docs.autodistill.com)
- [Autodistill GitHub](https://github.com/autodistill/autodistill)
- [YOLOv8 Docs](https://docs.ultralytics.com)
- [Available Base Models](https://github.com/autodistill/autodistill#-available-models)
- [Roboflow Blog](https://blog.roboflow.com/autodistill/)

---

## 📊 Estimated Timeline

| Task              | GPU Time    | CPU Time    |
|-------------------|-------------|-------------|
| Setup             | 2-5 min     | 2-5 min     |
| Label 1,007 imgs  | 15-30 min   | 3-6 hours   |
| Train 100 epochs  | 10-20 min   | 1-2 hours   |
| Inference (1 img) | < 1 sec     | 2-3 sec     |

**Total (GPU)**: ~30-60 minutes  
**Total (CPU)**: ~4-8 hours

---

## 🎓 Tips for Best Results

1. **Check first 10 labels manually**: Verify ontology is working
2. **Use validation split**: Default 80/20 train/valid is good
3. **Monitor training**: Watch for overfitting (val loss increases)
4. **Augmentation**: YOLOv8 auto-augments by default
5. **Ensemble**: Train multiple models and ensemble predictions

---

**Created**: 2025-10-31  
**Author**: GitHub Copilot  
**License**: Use freely for your ship detection project
