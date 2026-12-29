#!/usr/bin/env python3
"""Check the repository's schemas and game folders for structural mistakes.

- Every schema declares, and is valid against, JSON Schema Draft 2020-12.
- Every folder in games/ has a base schema and an example.json, and the
  example is a record of that same game.
- The optional x- keys match schema/extensions.schema.json and only name
  end-state keys that exist.

Record contents are validate.py's job. Prints one line per problem; exits 0
only if there are none.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

from jsonschema import Draft202012Validator
from jsonschema.exceptions import SchemaError

REPO_ROOT = Path(__file__).resolve().parent.parent
DRAFT = Draft202012Validator.META_SCHEMA["$id"]
# x- keys that describe the whole game, so a variant schema can't set them.
BASE_ONLY = {
    "x-display-name", "x-year-published", "x-teams", "x-elimination",
    "x-cooperative", "x-required-variant-count", "x-achievements",
}


def check_schema(path: Path) -> list[str]:
    try:
        schema = json.loads(path.read_text(encoding="utf-8"))
    except ValueError as e:
        return [f"invalid JSON: {e}"]
    if not isinstance(schema, dict):
        return ["schema is not a JSON object"]
    problems = []
    if schema.get("$schema") != DRAFT:
        problems.append(f"$schema is {schema.get('$schema')!r}, expected {DRAFT!r}")
    try:
        Draft202012Validator.check_schema(schema)
    except SchemaError as e:
        pointer = "/" + "/".join(str(p) for p in e.absolute_path)
        problems.append(f"{pointer}: {e.message}")
    return problems


def end_state_types(schema: dict) -> dict[str, str]:
    """Allowed end-state keys of one schema, each with its declared type."""
    node = schema
    for step in ("properties", "players", "items", "properties", "end_state"):
        node = node.get(step, {})
    specs = node.get("properties", {})
    return {
        key: specs.get(key, {}).get("type", "integer")
        for key in node.get("propertyNames", {}).get("enum", [])
    }


def condition_keys(condition: dict) -> list[tuple[str, str]]:
    """(end-state key, type it must have) for every key a condition reads."""
    kind = condition["type"]
    if kind in ("any_of", "all_of"):
        return [pair for c in condition["conditions"] for pair in condition_keys(c)]
    wanted = "boolean" if kind == "boolean_equals" else "integer"
    return [(key, wanted) for key in condition.get("keys") or [condition["key"]]]


def check_extensions(game_dir: Path, slug: str, extensions: dict) -> list[str]:
    """The x- keys of a game's schemas. See docs/SCHEMA.md."""
    try:
        schemas = {
            p.name.removesuffix(".schema.json"): json.loads(p.read_text(encoding="utf-8"))
            for p in sorted(game_dir.glob("*.schema.json"))
        }
    except ValueError:
        return []  # reported by check_schema
    problems = []
    base = schemas.get(slug, {})
    for name, schema in schemas.items():
        errors = [
            f"{name}: /{'/'.join(str(p) for p in e.absolute_path)}: {e.message}"
            for e in Draft202012Validator(extensions).iter_errors(schema)
        ]
        if errors:
            problems += errors
            continue

        if name != slug:
            for key in schema.keys() & BASE_ONLY:
                problems.append(f"{name}: {key} belongs in the base schema")
        types = end_state_types(base) | end_state_types(schema)
        named = [(key, "x-score-formula") for key in schema.get("x-score-formula", {})]
        named += [(key, "x-field-labels") for key in schema.get("x-field-labels", {})]
        grouped = [k for keys in schema.get("x-field-groups", {}).values() for k in keys]
        named += [(key, "x-field-groups") for key in grouped]
        problems += [f"{name}: {where}: {key!r} is not an end_state key"
                     for key, where in named if key not in types]
        problems += [f"{name}: x-field-groups: {key!r} is in more than one group"
                     for key in sorted({k for k in grouped if grouped.count(k) > 1})]

        slugs = [a["slug"] for a in schema.get("x-achievements", [])]
        problems += [f"{name}: x-achievements: duplicate slug {s!r}"
                     for s in sorted({s for s in slugs if slugs.count(s) > 1})]
        for achievement in schema.get("x-achievements", []):
            reads = condition_keys(achievement["condition"])
            for key, wanted in [(achievement["slug"], "boolean"), *reads]:
                if types.get(key) != wanted:
                    problems.append(f"{name}: x-achievements: {achievement['slug']}: "
                                    f"{key!r} is not a {wanted} end_state key")

    count = base.get("x-required-variant-count")
    if isinstance(count, int) and count > len(schemas) - 1:
        problems.append(f"x-required-variant-count is {count}, but there are "
                        f"only {len(schemas) - 1} variant schemas")
    return problems


def check_game_dir(game_dir: Path, extensions: dict) -> list[str]:
    # A folder may carry a year to tell same-titled games apart (coup.2012).
    slug = re.sub(r"\.\d{4}$", "", game_dir.name)
    problems = []
    if not (game_dir / f"{slug}.schema.json").is_file():
        problems.append(f"missing base schema {slug}.schema.json")
    problems += check_extensions(game_dir, slug, extensions)
    example = game_dir / "example.json"
    if not example.is_file():
        problems.append("missing example.json")
        return problems
    try:
        record = json.loads(example.read_text(encoding="utf-8"))
    except ValueError as e:
        return problems + [f"example.json: invalid JSON: {e}"]
    game = record.get("game") if isinstance(record, dict) else None
    if game != slug:
        problems.append(f"example.json is a record of {game!r}, expected {slug!r}")
    return problems


def main(root: Path = REPO_ROOT) -> int:
    schemas = sorted(root.glob("schema/*.json")) + sorted(root.glob("games/*/*.schema.json"))
    game_dirs = sorted(p for p in (root / "games").iterdir() if p.is_dir())
    if not schemas or not game_dirs:
        print(f"FAIL: no schemas or no games found under {root}")
        return 1

    extensions = json.loads((root / "schema/extensions.schema.json").read_text(encoding="utf-8"))
    problems = [(p, msg) for p in schemas for msg in check_schema(p)]
    problems += [(d, msg) for d in game_dirs for msg in check_game_dir(d, extensions)]
    for path, msg in problems:
        print(f"FAIL: {path.relative_to(root)}: {msg}")
    print(f"{len(schemas)} schemas, {len(game_dirs)} games, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
