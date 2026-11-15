#!/usr/bin/env python3
"""
Basic example: Generate API code from a metamodel using MOMENT.

This example shows the minimal code needed to use MOMENT for code generation.
"""

from pathlib import Path
from moment.metamodel.parser import parse_meta_model
from moment.metamodel.codegenerator import generate_meta_model_api, write_generated_code
from moment.shared.load_json_as_dict import load_json_as_dict


def main():
    # Path to the metamodel (adjust as needed)
    metamodel_path = Path("metamodel.json")
    output_dir = Path("generated")
    
    # Load the metamodel JSON file
    print(f"Loading metamodel from {metamodel_path}...")
    metamodel_dict = load_json_as_dict(metamodel_path)
    
    # Parse it into MOMENT's internal representation
    print("Parsing metamodel...")
    metamodel = parse_meta_model(metamodel_dict, import_mode="merge")
    
    # Generate the API code (classes, enums, serializers)
    print("Generating code...")
    classes, enums = generate_meta_model_api(metamodel)
    
    # Write the generated files to disk
    print(f"Writing generated code to {output_dir}...")
    output_dir.mkdir(parents=True, exist_ok=True)
    write_generated_code(classes, enums, output_dir)
    
    print("✓ Code generation complete!")
    print(f"  Generated {len(classes)} classes and {len(enums)} enums")
    print(f"  Output directory: {output_dir.resolve()}")
    print(f"  Main files:")
    print(f"    - class_code.py: All generated classes")
    print(f"    - enum_code.py: All generated enums")


if __name__ == "__main__":
    main()

