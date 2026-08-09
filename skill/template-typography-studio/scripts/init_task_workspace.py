from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any


SKILL_MARKER = Path("skill/template-typography-studio/SKILL.md")
A_FOLDER_NAME = "01_主模板图（A）"
B_FOLDER_NAME = "02_效果参考图（B，可选）"
TASK_SUBDIRS = ("临时文件", "成品迭代", "最终成品")
TASK_PATTERN = re.compile(r"^任务(?P<number>\d{3,})(?:_|$)")
INVALID_WINDOWS_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
RESERVED_WINDOWS_NAMES = {
    "CON",
    "PRN",
    "AUX",
    "NUL",
    *(f"COM{index}" for index in range(1, 10)),
    *(f"LPT{index}" for index in range(1, 10)),
}


def _sanitize_task_name(value: str) -> str:
    name = INVALID_WINDOWS_CHARS.sub("_", value.strip())
    name = re.sub(r"\s+", "_", name).strip(" ._")
    if not name:
        raise ValueError("Task name is empty after sanitization")
    if name.upper() in RESERVED_WINDOWS_NAMES:
        name = f"_{name}"
    return name[:80].rstrip(" ._")


def _next_task_number(work_root: Path) -> int:
    numbers: list[int] = []
    for path in work_root.iterdir():
        if not path.is_dir():
            continue
        match = TASK_PATTERN.match(path.name)
        if match:
            numbers.append(int(match.group("number")))
    return max(numbers, default=0) + 1


def create_task_workspace(
    package_root: Path, task_name: str, task_number: int | None = None
) -> dict[str, Any]:
    package_root = package_root.expanduser().resolve()
    if not package_root.is_dir():
        raise ValueError(f"Agent package root does not exist: {package_root}")
    if not (package_root / SKILL_MARKER).is_file():
        raise ValueError(
            "Agent package root is missing "
            f"{SKILL_MARKER.as_posix()}: {package_root}"
        )

    safe_name = _sanitize_task_name(task_name)
    work_root = package_root / "work"
    work_root.mkdir(exist_ok=True)
    reference_a = work_root / A_FOLDER_NAME
    reference_b = work_root / B_FOLDER_NAME
    reference_a.mkdir(exist_ok=True)
    reference_b.mkdir(exist_ok=True)

    if task_number is not None and task_number < 1:
        raise ValueError("Task number must be a positive integer")

    number = task_number or _next_task_number(work_root)
    while True:
        task_dir = work_root / f"任务{number:03d}_{safe_name}"
        try:
            task_dir.mkdir()
            break
        except FileExistsError:
            if task_number is not None:
                raise ValueError(f"Task directory already exists: {task_dir}") from None
            number += 1

    subdirectories: dict[str, str] = {}
    for name in TASK_SUBDIRS:
        path = task_dir / name
        path.mkdir()
        subdirectories[name] = str(path)

    return {
        "package_root": str(package_root),
        "work_root": str(work_root),
        "reference_a_folder": str(reference_a),
        "reference_b_folder": str(reference_b),
        "task_number": number,
        "task_directory": str(task_dir),
        "subdirectories": subdirectories,
    }


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create the isolated workspace for one typography task."
    )
    parser.add_argument("--root", required=True, type=Path, help="Agent package root")
    parser.add_argument("--name", required=True, help="Short task name")
    parser.add_argument("--number", type=int, help="Optional explicit task number")
    parser.add_argument("--json", action="store_true", help="Emit UTF-8 JSON")
    return parser.parse_args()


def main() -> int:
    args = _parse_args()
    try:
        result = create_task_workspace(args.root, args.name, args.number)
    except ValueError as exc:
        raise SystemExit(str(exc)) from exc

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(result["task_directory"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

