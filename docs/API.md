# MOMENT API Reference for MOTION

This document describes the public API of MOMENT that MOTION and other external projects can use for code generation.

## Overview

MOMENT provides a Python API for metamodel-based code generation. It takes a JSON metamodel definition and generates Python classes, enums, serializers, and other code structures based on configurable templates.

## Installation

### For Development (Editable Mode)

If MOMENT is in a nearby directory, install it in editable mode:

```bash
pip install -e ../path/to/MOMENT
```

This creates a link to the development version, so changes are immediately reflected.

### For Production (PyPI)

Once MOMENT is published to PyPI:

```bash
pip install moment
```

**Note**: Both installation methods use the same imports, so your code works with either.

## Core Entry Points

### 1. Main Code Generation Function

**Module**: `moment.metamodel.codegenerator`

**Primary Function**: `generate_meta_model_api()`

```python
from moment.metamodel.codegenerator import (
    generate_meta_model_api,
    write_generated_code,
)
from moment.metamodel.parser import parse_meta_model
from moment.shared.structure import structure_data

# Parse the metamodel JSON
metamodel_dict = load_metamodel_json("path/to/metamodel.json")
metamodel = parse_meta_model(metamodel_dict, import_mode="merge")

# Generate the API code
api_classes, enums = generate_meta_model_api(
    metamodel,
    naming_convention="snake_case",  # or "camelCase"
    formatter=None,  # Uses default if None
)

# Write to files
output_dir = Path("./generated")
write_generated_code(api_classes, enums, output_dir)
```

### 2. Metamodel Parser

**Module**: `moment.metamodel.parser`

**Primary Function**: `parse_meta_model()`

Parses a metamodel dictionary into MOMENT's internal representation.

```python
from moment.metamodel.parser import parse_meta_model

metamodel = parse_meta_model(
    metamodel_dict,
    import_mode="merge"  # "merge" for file-based, "import" for module-based
)
```

**Import Modes**:
- **`"merge"`** (default): For file-based submodel composition. Imports are file paths.
- **`"import"`**: For Python module references. Imports are module names.

### 3. Metamodel Merger

**Module**: `moment.metamodel.merger`

**Primary Function**: `merge_meta_models()`

Merges multiple metamodel files or modules into a single unified model.

```python
from moment.metamodel.merger import merge_meta_models
from pathlib import Path

merged_metamodel = merge_meta_models(
    base_metamodel,
    Path("path/to/submodel.json"),  # For merge mode
    import_mode="merge"
)
```

### 4. Code Generator

**Module**: `moment.metamodel.codegenerator`

**Primary Classes**:

- `CodeGenerator`: Main code generation engine
- `Formatter`: Base class for naming convention formatters
  - `CamelCaseFormatter`
  - `SnakeCaseFormatter`

## Configuration

### Via Configuration File

MOMENT uses a JSON configuration file to control code generation behavior:

```json
{
    "GenerateGetters": "true",
    "GenerateSetters": "true",
    "GenerateConstructors": "true",
    "StrictPrivacy": "true",
    "UseDoubleUnderscore": "false",
    "ExplicitTypeSafety": "true",
    "NamingConvention": "snake_case",
    "AllowUnreachableClasses": "false",
    "RelativeImports": "true",
    "Inheritance": "native",
    "ImportMode": "merge"
}
```

**Default location**: `moment/api_config.json`

Access programmatically:

```python
from moment.config import CONFIG_PATH

# Use default config
config = load_json_as_dict(CONFIG_PATH)
```

### Configuration Options

| Option | Type | Default | Description |
|--------|------|---------|-------------|
| `GenerateGetters` | boolean | "true" | Generate getter methods for attributes |
| `GenerateSetters` | boolean | "true" | Generate setter methods for attributes |
| `GenerateConstructors` | boolean | "true" | Generate __init__ constructors |
| `StrictPrivacy` | boolean | "true" | Enforce private field restrictions |
| `UseDoubleUnderscore` | boolean | "false" | Use `__attr` for private fields vs `_attr` |
| `ExplicitTypeSafety` | boolean | "true" | Add type hints to all methods |
| `NamingConvention` | enum | "snake_case" | Naming style: "snake_case" or "camelCase" |
| `AllowUnreachableClasses` | boolean | "false" | Allow classes not reachable from root |
| `RelativeImports` | boolean | "true" | Use relative imports in generated code |
| `Inheritance` | enum | "native" | Inheritance mode: "native" or "manual" |
| `ImportMode` | enum | "merge" | Import resolution: "merge" or "import" |

## Metamodel JSON Format

### Basic Structure

```json
{
  "classes": [
    {
      "name": "Customer",
      "attributes": [
        {
          "name": "id",
          "type": "int"
        }
      ],
      "associations": [],
      "inherits": []
    }
  ],
  "enums": [
    {
      "name": "OrderStatus",
      "values": ["PENDING", "SHIPPED", "DELIVERED"]
    }
  ]
}
```

### Class Definition

```json
{
  "name": "Order",
  "attributes": [
    {
      "name": "order_id",
      "type": "int",
      "lower_bound": 1,
      "upper_bound": 1
    }
  ],
  "associations": [
    {
      "name": "customer",
      "target": "Customer",
      "target_cardinality": [1, 1],
      "association_type": "ASSOCIATION"
    }
  ],
  "inherits": []
}
```

### Association Types

- `ASSOCIATION`: Regular reference (one-to-one or many-to-many)
- `COMPOSITION`: Strong ownership (child deleted with parent)
- `AGGREGATION`: Weak ownership (child can exist independently)

## Usage Examples

### Example 1: Basic Code Generation

```python
from pathlib import Path
from moment.metamodel.parser import parse_meta_model
from moment.metamodel.codegenerator import generate_meta_model_api, write_generated_code
from moment.shared.load_json_as_dict import load_json_as_dict

# Load metamodel
metamodel_dict = load_json_as_dict(Path("metamodel.json"))

# Parse it
metamodel = parse_meta_model(metamodel_dict)

# Generate code
classes, enums = generate_meta_model_api(metamodel)

# Write output
output_dir = Path("./generated_api")
write_generated_code(classes, enums, output_dir)

print(f"Generated code in {output_dir}")
```

### Example 2: With Custom Configuration

```python
from pathlib import Path
from moment.metamodel.parser import parse_meta_model
from moment.metamodel.codegenerator import (
    generate_meta_model_api,
    write_generated_code,
    get_formatter,
)
from moment.shared.load_json_as_dict import load_json_as_dict

# Load metamodel
metamodel_dict = load_json_as_dict(Path("metamodel.json"))
metamodel = parse_meta_model(metamodel_dict)

# Use camelCase formatter
formatter = get_formatter("camelCase")

# Generate with custom formatter
classes, enums = generate_meta_model_api(
    metamodel,
    naming_convention="camelCase",
    formatter=formatter
)

# Write output
output_dir = Path("./generated_api")
write_generated_code(classes, enums, output_dir)
```

### Example 3: Merge Multiple Metamodel Files

```python
from pathlib import Path
from moment.metamodel.parser import parse_meta_model
from moment.metamodel.merger import merge_meta_models
from moment.metamodel.codegenerator import generate_meta_model_api, write_generated_code
from moment.shared.load_json_as_dict import load_json_as_dict

# Load base metamodel
base_dict = load_json_as_dict(Path("base_model.json"))
base_model = parse_meta_model(base_dict, import_mode="merge")

# Merge with submodels
merged_model = merge_meta_models(
    base_model,
    Path("submodels/customer.json"),
    import_mode="merge"
)

# Generate code from merged model
classes, enums = generate_meta_model_api(merged_model)

# Write output
output_dir = Path("./generated_api")
write_generated_code(classes, enums, output_dir)
```

## Key Classes and Types

### MetaElement

Base class for all metamodel elements.

**Subclasses**:
- `MetaClass`: Represents a generated class
- `MetaEnum`: Represents a generated enum
- `MetaAttribute`: Represents a class attribute
- `MetaAssociation`: Represents a relationship between classes

### Generated Output Structure

MOMENT generates the following files:

```
output/
├── class_code.py          # All generated classes
├── enum_code.py           # All generated enums
├── serializer_code.py     # Serialization methods
└── __init__.py            # Package initialization
```

Each generated class includes:
- Typed attributes
- Getter/setter methods (if configured)
- Constructor method (if configured)
- Serialization methods
- String representation methods

## Error Handling

Common exceptions you may encounter:

```python
from moment.metamodel.merger import UnreachableClassError, ModelMergeError

try:
    merged_model = merge_meta_models(base_model, submodel_path)
except UnreachableClassError as e:
    print(f"Class not reachable from root: {e}")
except ModelMergeError as e:
    print(f"Merge failed: {e}")
```

## Logging

MOMENT uses Python's standard logging module:

```python
import logging

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)

# Or configure just MOMENT
moment_logger = logging.getLogger("moment")
moment_logger.setLevel(logging.DEBUG)
```

## Thread Safety

MOMENT's core functions are generally thread-safe for read operations on different metamodels. Do not modify metamodel objects from multiple threads simultaneously.

## Performance Considerations

- **Large metamodels**: Parsing and generation scale linearly with model size
- **Caching**: Parsed metamodels can be reused for multiple generation runs
- **Merging**: File-based merges (import_mode="merge") are slower for large hierarchies

## Migration Guide (from src to moment)

If you had code using the old `src` package name, update imports:

**Before**:
```python
from src.metamodel.parser import parse_meta_model
from src.metamodel.codegenerator import generate_meta_model_api
```

**After**:
```python
from moment.metamodel.parser import parse_meta_model
from moment.metamodel.codegenerator import generate_meta_model_api
```

All functionality remains the same; only the package name changed.

## Related Resources

- [README.md](../README.md) - Installation and CLI usage
- [API Configuration](../moment/api_config.json) - Default configuration options
- [Templates](../templates/) - Jinja2 templates for code generation

## Support

For issues or questions:
1. Check the [README.md](../README.md) for common use cases
2. Review the [test files](../tests/) for additional examples
3. Open an issue on the GitHub repository
