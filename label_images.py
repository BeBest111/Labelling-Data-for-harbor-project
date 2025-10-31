#!/usr/bin/env python3
"""
label_images.py
A small wrapper to run the `autodistill` CLI on a local folder of images.
It builds and runs the `autodistill` CLI command so you don't need to import
specific plugin modules in Python. This is intentionally minimal — see README
for usage and recommended base/target plugins.

Usage examples:
    python label_images.py --input ./images --output ./dataset \
        --base grounding_dino --target yolov8 \
        --ontology '{"prompt":"label"}'

This will run: autodistill images --base="grounding_dino" --target="yolov8" --ontology '{"prompt":"label"}' --output "./dataset"

"""
import argparse
import shlex
import subprocess
import json
from pathlib import Path


def build_command(args):
    cmd = ["autodistill", "images"]
    if args.base:
        cmd += ["--base", args.base]
    if args.target:
        cmd += ["--target", args.target]
    if args.ontology:
        # make sure ontology is valid JSON or pass-through string
        try:
            json.loads(args.ontology)
            cmd += ["--ontology", args.ontology]
        except Exception:
            # pass as string
            cmd += ["--ontology", args.ontology]
    if args.input:
        cmd += ["--input", str(args.input)]
    if args.output:
        cmd += ["--output", str(args.output)]
    if args.confidence:
        cmd += ["--confidence", str(args.confidence)]
    if args.num_workers is not None:
        cmd += ["--num-workers", str(args.num_workers)]
    if args.force:
        cmd += ["--force"]
    return cmd


def main():
    parser = argparse.ArgumentParser(description="Wrapper to run autodistill on a folder of images")
    parser.add_argument("--input", "-i", type=Path, default=Path("./images"), help="Input images folder")
    parser.add_argument("--output", "-o", type=Path, default=Path("./dataset"), help="Output dataset folder")
    parser.add_argument("--base", default="grounding_dino", help="Base model plugin name (e.g. grounding_dino or grounded_sam)")
    parser.add_argument("--target", default="yolov8", help="Target model plugin name (e.g. yolov8)")
    parser.add_argument("--ontology", default=None, help='Ontology JSON string, e.g. "{\"prompt\":\"label\"}" or path to JSON file')
    parser.add_argument("--ontology-file", type=Path, default=Path("./ship_ontology.json"), help="Path to ontology JSON file (default: ship_ontology.json)")
    parser.add_argument("--confidence", type=float, default=None, help="Confidence threshold for predictions saved to dataset (if supported)")
    parser.add_argument("--num-workers", type=int, default=None, help="Number of workers for labeling")
    parser.add_argument("--force", action="store_true", help="Force overwrite existing output")
    args = parser.parse_args()

    args.input = Path(args.input)
    args.output = Path(args.output)

    # If no ontology provided, try to load from file
    if args.ontology is None:
        if args.ontology_file and args.ontology_file.exists():
            with open(args.ontology_file, 'r') as f:
                ontology_dict = json.load(f)
                args.ontology = json.dumps(ontology_dict)
                print(f"Loaded ontology from {args.ontology_file}")
                print(f"Classes: {list(ontology_dict.values())}")
        else:
            print(f"Warning: No ontology provided and {args.ontology_file} not found.")
            args.ontology = '{"ship":"ship"}'  # fallback

    if not args.input.exists() or not any(args.input.iterdir()):
        print(f"Input folder '{args.input}' does not exist or is empty. Put your images there and retry.")
        return

    cmd = build_command(args)

    print("Running command:")
    print(" ".join(shlex.quote(x) for x in cmd))

    try:
        subprocess.run(cmd, check=True)
    except FileNotFoundError:
        print("`autodistill` CLI not found. Did you run `pip install -r requirements.txt`?")
    except subprocess.CalledProcessError as e:
        print(f"autodistill exited with code {e.returncode}")


if __name__ == "__main__":
    main()
