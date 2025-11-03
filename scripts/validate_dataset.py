#!/usr/bin/env python3
import json
import sys
from pathlib import Path

try:
    from jsonschema import Draft202012Validator
except Exception as e:
    print("jsonschema package is required. Install with: pip install jsonschema", file=sys.stderr)
    raise


def main():
    root = Path(__file__).resolve().parents[1]
    data_path = root / 'data' / 'animals.json'
    schema_path = root / 'data' / 'schema' / 'animals.schema.json'

    if not data_path.exists():
        print(f"No dataset at {data_path}. Nothing to validate.")
        return 0

    schema = json.loads(schema_path.read_text(encoding='utf-8'))
    data = json.loads(data_path.read_text(encoding='utf-8'))

    validator = Draft202012Validator(schema)
    errors = sorted(validator.iter_errors(data), key=lambda e: e.path)
    if errors:
        for err in errors:
            loc = "/".join([str(p) for p in err.path])
            print(f"Schema error at {loc or '<root>'}: {err.message}", file=sys.stderr)
        return 1
    print("Dataset is valid against schema.")
    return 0


if __name__ == '__main__':
    sys.exit(main())


