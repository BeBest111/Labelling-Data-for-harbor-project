# Example Ontology Files

This folder contains example ontology JSON files for different ship detection scenarios.

## ship_ontology.json (default)
The main ontology file with 5 ship types:
- cargo carrier
- container ship
- fishing boat
- ore carrier
- passenger ship

## How to create custom ontology

Create a JSON file with this structure:
```json
{
  "prompt text for base model": "output_class_name",
  "another prompt": "another_class"
}
```

### Example 1: Simple ship/boat detection
```json
{
  "ship": "ship",
  "boat": "boat",
  "vessel": "vessel"
}
```

### Example 2: Military vs civilian
```json
{
  "military ship": "military",
  "warship": "military",
  "aircraft carrier": "military",
  "civilian ship": "civilian",
  "cargo ship": "civilian",
  "cruise ship": "civilian"
}
```

### Example 3: Size-based
```json
{
  "large ship": "large",
  "big vessel": "large",
  "small boat": "small",
  "yacht": "small",
  "medium ship": "medium"
}
```

## Tips for good prompts

1. **Be specific**: "container ship" works better than just "ship"
2. **Use multiple prompts**: Map similar prompts to the same class
3. **Test iteratively**: Start with a few images, check results, refine prompts
4. **Use domain language**: Technical terms often work better (e.g., "ore carrier" vs "mining ship")

## Using custom ontology

```bash
python label_images.py --ontology-file my_custom_ontology.json
```

Or specify directly:
```bash
python label_images.py --ontology '{"cargo ship":"cargo","tanker":"tanker"}'
```
