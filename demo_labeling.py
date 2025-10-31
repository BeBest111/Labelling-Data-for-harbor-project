#!/usr/bin/env python3
"""
demo_labeling.py - Demo auto-labeling với visualization
Sẽ label 10 ảnh đầu tiên và hiển thị kết quả với bounding boxes
"""
import os
import sys
from pathlib import Path

# Check imports
try:
    from autodistill_grounding_dino import GroundingDINO
    from autodistill.detection import CaptionOntology
    import cv2
    import supervision as sv
except ImportError as e:
    print(f"❌ Missing dependency: {e}")
    print("Installing required packages...")
    os.system(f"{sys.executable} -m pip install -q autodistill-grounding-dino supervision opencv-python")
    print("Please run the script again after installation completes.")
    sys.exit(1)

print("🚢 Ship Detection Demo - Auto-labeling 10 ảnh")
print("=" * 60)
print()

# Setup paths
images_dir = Path("images")
output_dir = Path("demo_output")
output_dir.mkdir(exist_ok=True)

# Get first 10 images
image_files = sorted(list(images_dir.glob("*.jpg")))[:10]
print(f"📸 Found {len(image_files)} images to process")
print()

# Load ontology
ontology_file = Path("ship_ontology.json")
if ontology_file.exists():
    import json
    with open(ontology_file) as f:
        ontology_dict = json.load(f)
    print("🎯 Ship classes from ontology:")
    for i, (prompt, cls) in enumerate(ontology_dict.items(), 1):
        print(f"   {i}. {prompt} → {cls}")
else:
    ontology_dict = {
        "cargo carrier": "cargo_carrier",
        "container ship": "container_ship",
        "fishing boat": "fishing_boat",
        "ore carrier": "ore_carrier",
        "passenger ship": "passenger_ship"
    }
    print("⚠️  Using default ontology")

print()
print("🤖 Loading Grounding DINO model...")
print("   (First run will download model weights ~600MB)")
print()

# Initialize model
try:
    base_model = GroundingDINO(ontology=CaptionOntology(ontology_dict))
    print("✅ Model loaded successfully")
except Exception as e:
    print(f"❌ Error loading model: {e}")
    sys.exit(1)

print()
print("🔍 Processing images...")
print("-" * 60)

# Process each image
results = []
for idx, img_path in enumerate(image_files, 1):
    print(f"\n[{idx}/10] Processing: {img_path.name}")
    
    try:
        # Run detection
        detections = base_model.predict(str(img_path))
        
        # Load image
        image = cv2.imread(str(img_path))
        if image is None:
            print(f"   ⚠️  Could not load image")
            continue
        
        # Count detections
        num_detections = len(detections) if detections else 0
        print(f"   Found {num_detections} ship(s)")
        
        if num_detections > 0:
            # Annotate image
            box_annotator = sv.BoxAnnotator()
            label_annotator = sv.LabelAnnotator()
            
            # Create labels
            labels = []
            for _, _, confidence, class_id, _, _ in detections:
                class_name = base_model.ontology.classes()[class_id]
                labels.append(f"{class_name} {confidence:.2f}")
                print(f"      → {class_name} (confidence: {confidence:.2f})")
            
            # Draw annotations
            annotated = box_annotator.annotate(scene=image.copy(), detections=detections)
            annotated = label_annotator.annotate(scene=annotated, detections=detections, labels=labels)
            
            # Save annotated image
            output_path = output_dir / f"labeled_{img_path.name}"
            cv2.imwrite(str(output_path), annotated)
            
            results.append({
                'image': img_path.name,
                'detections': num_detections,
                'labels': labels
            })
        else:
            print(f"   ℹ️  No ships detected")
            # Save original image for comparison
            output_path = output_dir / f"labeled_{img_path.name}"
            cv2.imwrite(str(output_path), image)
            
    except Exception as e:
        print(f"   ❌ Error: {e}")
        continue

print()
print("=" * 60)
print("✅ Demo Complete!")
print()
print(f"📁 Results saved to: {output_dir.absolute()}/")
print()
print("📊 Summary:")
total_detections = sum(r['detections'] for r in results)
print(f"   • Processed: {len(image_files)} images")
print(f"   • Total ships detected: {total_detections}")
print(f"   • Average per image: {total_detections/len(results) if results else 0:.1f}")
print()
print("🖼️  View annotated images:")
print(f"   ls -lh {output_dir}/")
print()
print("💡 To view images:")
print(f"   eog {output_dir}/*.jpg  # or use your image viewer")
