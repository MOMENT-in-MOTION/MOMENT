#!/usr/bin/env python3
"""
Advanced example: Generate API code with custom configuration.

This example shows how to customize code generation using formatters
and other MOMENT features.
"""

from pathlib import Path
from moment.metamodel.parser import parse_meta_model
from moment.metamodel.codegenerator import (
    generate_meta_model_api,
    write_generated_code,
    get_formatter,
)
from moment.shared.load_json_as_dict import load_json_as_dict


def main():
    # Configuration
    metamodel_path = Path("metamodel.json")
    output_dir = Path("generated")
    naming_convention = "camelCase"  # or "snake_case"
    
    # Load metamodel
    print(f"Loading metamodel from {metamodel_path}...")
    metamodel_dict = load_json_as_dict(metamodel_path)
    
    # Parse metamodel
    print("Parsing metamodel...")
    metamodel = parse_meta_model(metamodel_dict, import_mode="merge")
    
    # Get the formatter for the desired naming convention
    print(f"Using formatter: {naming_convention}")
    formatter = get_formatter(naming_convention)
    
    # Generate code with custom configuration
    print("Generating code with custom configuration...")
    classes, enums = generate_meta_model_api(
        metamodel,
        naming_convention=naming_convention,
        formatter=formatter
    )
    
    # Write generated code
    print(f"Writing generated code to {output_dir}...")
    output_dir.mkdir(parents=True, exist_ok=True)
    write_generated_code(classes, enums, output_dir)
    
    # Print summary
    print("\n✓ Code generation complete!")
    print(f"  Generated {len(classes)} classes and {len(enums)} enums")
    print(f"  Naming convention: {naming_convention}")
    print(f"  Output directory: {output_dir.resolve()}")


if __name__ == "__main__":
    main()
