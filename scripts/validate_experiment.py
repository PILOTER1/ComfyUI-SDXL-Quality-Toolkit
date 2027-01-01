#!/usr/bin/env python3
"""Validate basic metadata for a ComfyUI SDXL experiment."""
import json
import sys
from pathlib import Path

REQUIRED = ("schema_version", "checkpoint", "resolution", "sampler",
            "scheduler", "steps", "cfg", "seed")

def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/validate_experiment.py <experiment.json>")
        return 2

    path = Path(sys.argv[1])
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read valid JSON: {exc}")
        return 1

    errors = [f"Missing required field: {key}" for key in REQUIRED if key not in data]
    resolution = data.get("resolution", {})
    if not isinstance(resolution, dict):
        errors.append("resolution must be an object")
    else:
        for dimension in ("width", "height"):
            value = resolution.get(dimension)
            if not isinstance(value, int) or value <= 0:
                errors.append(f"resolution.{dimension} must be a positive integer")

    for key in ("steps", "seed"):
        value = data.get(key)
        if key in data and (not isinstance(value, int) or value < 0):
            errors.append(f"{key} must be a non-negative integer")

    cfg = data.get("cfg")
    if "cfg" in data and (not isinstance(cfg, (int, float)) or cfg < 0):
        errors.append("cfg must be a non-negative number")

    if errors:
        print("\n".join(f"ERROR: {item}" for item in errors))
        return 1

    print(f"OK: {path} contains the required experiment metadata.")
    if data.get("tested") is False:
        print("NOTE: this experiment is marked as untested.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
