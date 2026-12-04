# MOMENT

## Installation

Python 3.12 or newer is required.

Install the required dependencies using [uv](https://docs.astral.sh/uv/):

```bash
uv sync
```

For production only (no dev dependencies):

```bash
uv sync --no-dev
```

## Usage

MOMENT is executable via the command line:

```bash
uv run python -m src.main <path-to-metamodel> [OPTIONS]
```

The metamodel must be a `.json` file.

### Arguments

| Argument            | Description                        |
|---------------------|------------------------------------|
| `path-to-metamodel` | Path to the metamodel JSON file    |

### Options

| Option                        | Description                                                                                       |
|-------------------------------|---------------------------------------------------------------------------------------------------|
| `-o`, `--output <path>`       | Output directory for generated files (default: `project-root/output/`)                            |
| `-c`, `--config <path>`       | API configuration JSON file (default: `src/api_config.json` in the project)                       |
| `-v`, `--verbose`             | Enables debug-level logging; defaults to info level                                                |

### Examples

Generate Python API code from a metamodel:

```bash
uv run python -m src.main path/to/metamodel.json
```

Use a different API configuration file with `--config`:

```bash
uv run python -m src.main path/to/metamodel.json --config path/to/api_config.json
```

## API Configuration

The generated API can be customized by modifying the configuration file located at `src/api_config.json`.

### Default Configuration

```json
{
    "GenerateGetters": "true",
    "GenerateSetters": "true",
    "GenerateConstructors": "true",
    "GenerateHasFunctions": "true",
    "StrictPrivacy": "true",
    "UseDoubleUnderscore": "false",
    "ExplicitTypeSafety": "true",
    "NamingConvention": "snake_case",
    "AllowUnreachableClasses": "true",
    "RelativeImports": "true",
    "Inheritance": "native",
    "ImportMode": "merge",
    "SerializationFormat": [
        "json",
        "xml"
    ],
    "DeserializationFormat": [
        "json",
        "xml"
    ]
}
```

### Configuration Options

#### Code Generation

Enable or disable the automatic creation of class methods using:
- `GenerateGetters` - generates getter methods for all fields
- `GenerateSetters` - generates setter methods for all fields
- `GenerateConstructors` - generates constructor methods for all fields
- `GenerateHasFunctions` - generates Has-Functions for all fields

Each accepts a string value of either "true" or "false".

`SerializationFormat` and `DeserializationFormat` each accept a list of
supported formats (`"json"` and/or `"xml"`). Deserialization is disabled when
`DeserializationFormat` is omitted, `null`, or empty, and requires
`GenerateConstructors` to be `"true"`.

##### Getters  
Getters will be generated following a template like so:
```python
    def get_test(self) -> Test:
        """Generated getter for _test"""
        if self._test is None:
            raise ValueError("Field '_test' has not been initialized.")
        return self._test
```
##### Setters
Setters will be generated following a template like so:
```python
    def set_test(self, value: Test) -> None:
        """
        Generated setter for _test

        Args:
            value: The new value to assign to the "_test" attribute
        """
        if not isinstance(value, Test):
            raise TypeError(
                f"Expected 'Test' for '_test', got {type(value).__name__!r}"
            )
        self._test = value
```
##### Constructors
Constructors will be generated following a template like so:
```python
    def __init__(self, test: Test, name: str = "root") -> None:
        """Generated constructor for Tester"""
        if not isinstance(test, Test):
            raise TypeError(
                f"Expected 'Test' for '_test', got {type(test).__name__!r}"
            )

        self._test = test
        if not isinstance(name, str):
            raise TypeError(
                f"Expected 'str' for '_name', got {type(name).__name__!r}"
            )

        self._name = name
```
##### Has-Functions
Has-Functions will be generated following a template like so:
```python
    def has_test(self) -> bool:
        """Generated has function for _test"""
        if self._test is None:
            return False
        return True
```
##### `StrictPrivacy` prefixes generated fields with an underscore. Set
`UseDoubleUnderscore` to `"true"` to use two leading underscores instead.

#### Naming Convention

Control the casing style of the generated code using `NamingConvention`.
Supported values: `"snake_case"` and `"camelCase"`

#### Import Mode

The `ImportMode` setting controls how the metamodel resolver handles imports and references.

**`"merge"` mode (default):**
- Used for file-based metamodel composition
- Imports are specified as file paths (e.g., `"path/to/submodel.json"`)
- Merges referenced submodels into the main metamodel
- All class/enum references must be resolvable within the merged model
- **Example import_link:** `"models/customer.json"` or `"C:/models/order.json"`

**`"import"` mode:**
- Used for module-based external references
- Imports are specified as Python module names (e.g., `"customer_service.models"`)
- Does NOT merge external submodels (assumes they're provided as installed Python packages)
- Local classes/enums within the model are still resolved
- External targets are emitted as Python imports in generated code and must be importable at runtime
- **Example import_link:** `"customer_service.models"` or `"models.customer"`

**Error Handling:** If you see error messages about mismatched import modes, verify that your metamodel's `import_link` values match your configured `ImportMode`:
- File paths (e.g., `".json"`) require `ImportMode: "merge"`
- Module names (e.g., `"package.module"`) require `ImportMode: "import"`

#### Other Options

- `AllowUnreachableClasses` - permits classes not reachable from root class ("true" or "false")
- `RelativeImports` - generates relative imports in output code ("true" or "false")
- `Inheritance` - inheritance strategy: `"native"` or `"manual"`
- `ExplicitTypeSafety` - generates runtime type checks in constructors and setters ("true" or "false")
- `UseDoubleUnderscore` - uses double underscore for private attributes ("true" or "false")

## Metamodel Structure

### Import Links Configuration

When authoring your JSON metamodel, use the `import_link` field to reference external content:

**For merge mode (file-based submodels):**
```json
{
  "name": "OrderModel",
  "classes": [
    {
      "name": "Order",
      "attributes": [],
      "associations": [
        {
          "name": "customer",
          "target": "Customer",
          "multiplicity": "[1]",
          "association_type": "REFERENCE",
          "import_link": "models/customer.json"
        }
      ],
      "inherits": []
    }
  ],
  "enums": []
}
```

**For import mode (Python module references):**
```json
{
  "name": "OrderModel",
  "classes": [
    {
      "name": "Order",
      "attributes": [],
      "associations": [
        {
          "name": "customer",
          "target": "Customer",
          "multiplicity": "[1]",
          "association_type": "REFERENCE",
          "import_link": "customer_service.models"
        }
      ],
      "inherits": []
    }
  ],
  "enums": []
}
```

### Local vs. External References

In `import` mode, you can reference both local and external targets:

```json
{
  "name": "OrderModel",
  "classes": [
    {
      "name": "Order",
      "attributes": [],
      "associations": [
        {
          "name": "items",
          "target": "OrderItem",
          "multiplicity": "[0..*]",
          "association_type": "COMPOSITION"
        },
        {
          "name": "customer",
          "target": "Customer",
          "multiplicity": "[1]",
          "association_type": "REFERENCE",
          "import_link": "customer_service.models"
        }
      ],
      "inherits": []
    },
    {
      "name": "OrderItem",
      "attributes": [],
      "associations": [],
      "inherits": []
    }
  ],
  "enums": []
}
```

The `items` target is defined locally because it has no `import_link`. The
`customer` target is external and is emitted as a Python import.

## Testing

Run all tests using pytest:

```bash
uv run python -m pytest
```

Run a specific test file:

```bash
uv run python -m pytest tests/integration/codegenerator/test_codegenerator.py -v
```

### Code Coverage

Run tests with coverage report:

```bash
uv run python -m pytest --cov=src
```

Generate HTML coverage report:

```bash
uv run python -m pytest --cov=src --cov-report=html
```

View the HTML report by opening `htmlcov/index.html` in your browser.

## Linting

This project uses pylint for code quality checks. Run pylint on the source and test files:

```bash
uv run python -m pylint src/ tests/
```

## Documentation (Developers)

Install the documentation dependencies from the repository root:

```bash
python -m pip install sphinx sphinx-rtd-theme sphinx-autodoc-typehints
```

Generate API pages and build the HTML site:

```bash
cd docs
sphinx-apidoc --implicit-namespaces --force --maxdepth 2 --templatedir source/_templates/apidoc -o source ../src
sphinx-build -b html source build/html
```

The finished site is in `docs/build/html`. Open `index.html` through a local
HTTP server to use Sphinx search reliably. Regenerate the API pages after
changing the source package structure; CI performs both steps automatically.

## Licensing

This project uses the BSD 3-Clause License.
