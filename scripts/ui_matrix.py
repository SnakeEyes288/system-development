#!/usr/bin/env python3
"""Create and check the UI experiment matrix for a design scope."""

import argparse
import hashlib
import itertools
import json
import sys
from pathlib import Path

SKILL_GROUPS = {
    "ux": ("ui-ux-designer", "ui-ux-pro-max"),
    "frontend": ("frontend-design", "design-taste-frontend", "hallmark"),
    "review": ("impeccable", "web-design-guidelines"),
    "system": ("design", "design-system", "ui-styling"),
}
STATUSES = ("pending", "blocked", "complete")


def combinations() -> dict:
    return {
        f"UI{number:02d}": dict(zip(SKILL_GROUPS, skills))
        for number, skills in enumerate(itertools.product(*SKILL_GROUPS.values()), 1)
    }


def project_path(project: Path, value: str, suffix: str) -> Path:
    if not isinstance(value, str) or not value.strip() or value.strip() != value:
        raise ValueError(f"Expected a project-relative {suffix} file path.")
    relative = Path(value)
    if relative.anchor or ".." in relative.parts or relative.suffix.lower() != suffix:
        raise ValueError(f"Expected a project-relative {suffix} file path: {value!r}.")
    path = (project / relative).resolve()
    if not path.is_relative_to(project):
        raise ValueError(f"Path is outside the project: {value!r}.")
    return path


def _unique_object(pairs: list) -> dict:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"Duplicate key in matrix: {key!r}.")
        result[key] = value
    return result


def _relative(project: Path, path: Path) -> str:
    return path.relative_to(project).as_posix()


def init_matrix(project: Path, manifest: str) -> Path:
    path = project_path(project, manifest, ".json")
    experiments = path.parent / "experiments"
    payload = {
        "schema_version": 1,
        "variants": {
            identifier: {
                "skills": skills,
                "status": "pending",
                "experiment": _relative(project, experiments / f"{identifier}.html"),
                "evidence": {},
            }
            for identifier, skills in combinations().items()
        },
        "finalists": [],
    }
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        json.dump(payload, stream, indent=2, ensure_ascii=False)
        stream.write("\n")
    return path


def _check_row(identifier: str, row: object, skills: dict, project: Path) -> Path:
    if not isinstance(row, dict) or row.get("skills") != skills:
        raise ValueError(f"{identifier}: skill combination differs from the matrix.")
    state = row.get("status")
    if state not in STATUSES:
        raise ValueError(f"{identifier}: invalid status.")
    if state == "blocked":
        reason = row.get("blocker")
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError(f"{identifier}: blocked (add a blocker reason).")
        raise ValueError(f"{identifier}: blocked ({reason.strip()}).")
    if state == "pending":
        raise ValueError(f"{identifier}: pending.")
    evidence = row.get("evidence")
    if (not isinstance(evidence, dict)
            or set(evidence) != set(skills.values())
            or any(not isinstance(value, str) or not value.strip() for value in evidence.values())):
        raise ValueError(f"{identifier}: evidence is required for each of its four skills.")
    return project_path(project, row.get("experiment"), ".html")


def check_matrix(project: Path, manifest: str) -> tuple[str, list[str]]:
    path = project_path(project, manifest, ".json")
    contents = path.read_bytes()
    matrix = json.loads(contents.decode("utf-8-sig"), object_pairs_hook=_unique_object)
    variants = matrix.get("variants") if isinstance(matrix, dict) and matrix.get("schema_version") == 1 else None
    expected = combinations()
    if not isinstance(variants, dict) or set(variants) != set(expected):
        raise ValueError(f"Matrix must contain exactly the {len(expected)} expected variant IDs.")

    digest = hashlib.sha256(contents)
    failures = []
    used_paths = set()
    for identifier, skills in expected.items():
        try:
            experiment = _check_row(identifier, variants[identifier], skills, project)
            if experiment in used_paths:
                raise ValueError(f"{identifier}: experiment path is shared with another variant.")
            data = experiment.read_bytes()
            if not data.strip():
                raise ValueError(f"{identifier}: experiment file is empty.")
        except (OSError, ValueError) as error:
            message = str(error)
            if not message.startswith(f"{identifier}:"):
                message = f"{identifier}: {message}"
            failures.append(message)
            continue
        used_paths.add(experiment)
        digest.update(hashlib.sha256(data).digest())
    if failures:
        raise ValueError("UI matrix is incomplete:\n" + "\n".join(failures))

    finalists = matrix.get("finalists")
    if (not isinstance(finalists, list)
            or len(finalists) not in (3, 4)
            or any(not isinstance(item, str) or item not in expected for item in finalists)
            or len(set(finalists)) != len(finalists)):
        raise ValueError("Select 3 or 4 distinct finalist IDs from the completed UI matrix.")
    return digest.hexdigest(), finalists


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project-dir", default=".", help="Project root directory")
    parser.add_argument("command", choices=("init", "check"))
    parser.add_argument("matrix", help="Project-relative JSON file for this design scope")
    args = parser.parse_args()
    try:
        project = Path(args.project_dir).resolve(strict=True)
        if not project.is_dir():
            raise ValueError("Project path must be a directory.")
        if args.command == "init":
            path = init_matrix(project, args.matrix)
            print(f"Created {len(combinations())} pending variants in {_relative(project, path)}.")
        else:
            digest, finalists = check_matrix(project, args.matrix)
            print(f"All {len(combinations())} variants ready. Finalists: {', '.join(finalists)}.")
            print(f"Matrix revision: sha256:{digest}")
        return 0
    except (OSError, RuntimeError, ValueError) as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
