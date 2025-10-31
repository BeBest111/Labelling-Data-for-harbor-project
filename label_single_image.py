#!/usr/bin/env python3
"""
label_single_image.py - Label một ảnh cụ thể và hiển thị kết quả
"""
import sys
from pathlib import Path

# Check imports
try:
    from autodistill_grounding_dino import GroundingDINO
    from autodistill.detection import CaptionOntology
    import cv2
    import supervision as sv
    import json
except ImportError as e:
    print(f"❌ Missing dependency: {e}")
    sys.exit(1)

# Get image path from command line
if len(sys.argv) < 2:
    print("Usage: python label_single_image.py <image_path>")
    sys.exit(1)

image_path = Path(sys.argv[1])
if not image_path.exists():
    print(f"❌ Image not found: {image_path}")
    sys.exit(1)

print(f"🚢 Ship Detection - Labeling: {image_path.name}")
print("=" * 60)
print()

# Load ontology
ontology_file = Path("ship_ontology.json")
if ontology_file.exists():
    with open(ontology_file) as f:
        ontology_dict = json.load(f)
    print("🎯 Ship classes:")
    for prompt, cls in ontology_dict.items():
        print(f"   • {prompt} → {cls}")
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

# Initialize model
base_model = GroundingDINO(ontology=CaptionOntology(ontology_dict))
print("✅ Model loaded")
print()

# Run detection
print("🔍 Running detection...")
detections = base_model.predict(str(image_path))

# Load image
image = cv2.imread(str(image_path))
if image is None:
    print(f"❌ Could not load image")
    sys.exit(1)

# Count detections
num_detections = len(detections) if detections else 0
print(f"✅ Found {num_detections} ship(s)")
print()

if num_detections > 0:
    # Show detections
    print("📋 Detected ships:")
    for i, (_, _, confidence, class_id, _, _) in enumerate(detections, 1):
        class_name = base_model.ontology.classes()[class_id]
        print(f"   {i}. {class_name:20s} (confidence: {confidence:.3f})")
    
    print()
    
    # Annotate image
    box_annotator = sv.BoxAnnotator(thickness=3)
    label_annotator = sv.LabelAnnotator(text_scale=0.8, text_thickness=2)
    
    # Create labels
    labels = []
    for _, _, confidence, class_id, _, _ in detections:
        class_name = base_model.ontology.classes()[class_id]
        labels.append(f"{class_name} {confidence:.2f}")
    
    # Draw annotations
    annotated = box_annotator.annotate(scene=image.copy(), detections=detections)
    annotated = label_annotator.annotate(scene=annotated, detections=detections, labels=labels)
    
    # Save annotated image
    output_path = Path("labeled_output") / f"labeled_{image_path.name}"
    output_path.parent.mkdir(exist_ok=True)
    cv2.imwrite(str(output_path), annotated)
    
    print(f"💾 Saved annotated image to: {output_path}")
    print()
    print(f"🖼️  View with: eog {output_path}")
else:
    print("ℹ️  No ships detected in this image")
    output_path = Path("labeled_output") / f"labeled_{image_path.name}"
    output_path.parent.mkdir(exist_ok=True)
    cv2.imwrite(str(output_path), image)
    print(f"💾 Saved original image to: {output_path}")
