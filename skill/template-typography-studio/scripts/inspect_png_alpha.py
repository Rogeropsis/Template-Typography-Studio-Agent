#!/usr/bin/env python3
"""Inspect PNG/RGBA transparency without overstating what pixel checks prove."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

try:
    from PIL import Image, UnidentifiedImageError
except ImportError as exc:  # pragma: no cover - exercised only without the dependency
    Image = None  # type: ignore[assignment]
    UnidentifiedImageError = OSError  # type: ignore[assignment,misc]
    PILLOW_IMPORT_ERROR = exc
else:
    PILLOW_IMPORT_ERROR = None


LIMITATIONS = [
    "Pixel metadata cannot prove that a checkerboard pattern was not baked into visible artwork.",
    "This check does not assess text accuracy, readability, template fidelity, or semantic correctness.",
    "Potential halos, color fringes, and subjective edge quality still require high-zoom visual review.",
]


def _rounded_fraction(count: int, total: int) -> float:
    return round(count / total, 6) if total else 0.0


def _border_values(alpha: Any, width: int, height: int) -> list[int]:
    if width == 1 or height == 1:
        return list(alpha.tobytes())

    values: list[int] = []
    values.extend(alpha.crop((0, 0, width, 1)).tobytes())
    values.extend(alpha.crop((0, height - 1, width, height)).tobytes())
    values.extend(alpha.crop((0, 1, 1, height - 1)).tobytes())
    values.extend(alpha.crop((width - 1, 1, width, height - 1)).tobytes())
    return values


def inspect_png(path: str | Path) -> dict[str, Any]:
    """Return a JSON-serializable, conservative transparency report."""
    image_path = Path(path).expanduser().resolve()
    report: dict[str, Any] = {
        "path": str(image_path),
        "passed": False,
        "checks": {},
        "warnings": [],
        "errors": [],
        "limitations": list(LIMITATIONS),
    }

    if not image_path.is_file():
        report["errors"].append("File does not exist or is not a regular file.")
        return report

    if Image is None:
        report["errors"].append(
            f"Pillow is required for inspection: {PILLOW_IMPORT_ERROR}"
        )
        return report

    try:
        with Image.open(image_path) as source:
            source.load()
            image_format = source.format or "UNKNOWN"
            source_mode = source.mode
            width, height = source.size
            source_bands = source.getbands()
            alpha_declared = "A" in source_bands or "transparency" in source.info

            report["file"] = {
                "format": image_format,
                "source_mode": source_mode,
                "width": width,
                "height": height,
                "source_bands": list(source_bands),
            }

            checks = report["checks"]
            checks["format_is_png"] = image_format.upper() == "PNG"
            checks["source_mode_is_rgba"] = source_mode == "RGBA"
            checks["alpha_channel_present"] = alpha_declared

            if not alpha_declared:
                checks["has_fully_transparent_pixels"] = False
                checks["has_visible_pixels"] = True
                checks["canvas_is_not_fully_opaque"] = False
                report["errors"].append("The source image has no alpha channel.")
            else:
                rgba = source.convert("RGBA")
                alpha = rgba.getchannel("A")
                minimum_alpha, maximum_alpha = alpha.getextrema()
                histogram = alpha.histogram()
                total_pixels = width * height
                transparent_pixels = histogram[0]
                opaque_pixels = histogram[255]
                translucent_pixels = total_pixels - transparent_pixels - opaque_pixels
                content_bbox = alpha.getbbox()

                report["alpha"] = {
                    "minimum": minimum_alpha,
                    "maximum": maximum_alpha,
                    "transparent_fraction": _rounded_fraction(
                        transparent_pixels, total_pixels
                    ),
                    "translucent_fraction": _rounded_fraction(
                        translucent_pixels, total_pixels
                    ),
                    "opaque_fraction": _rounded_fraction(opaque_pixels, total_pixels),
                    "visible_content_bbox": list(content_bbox) if content_bbox else None,
                }

                checks["has_fully_transparent_pixels"] = minimum_alpha == 0
                checks["has_visible_pixels"] = maximum_alpha > 0
                checks["canvas_is_not_fully_opaque"] = minimum_alpha < 255

                if content_bbox:
                    left, top, right, bottom = content_bbox
                    margins = {
                        "left": left,
                        "top": top,
                        "right": width - right,
                        "bottom": height - bottom,
                    }
                    report["alpha"]["transparent_margins_px"] = margins
                    if any(value == 0 for value in margins.values()):
                        report["warnings"].append(
                            "Visible content reaches a canvas edge; inspect for clipping."
                        )

                border_values = _border_values(alpha, width, height)
                visible_border = sum(value > 0 for value in border_values)
                opaque_border = sum(value == 255 for value in border_values)
                border_total = len(border_values)
                report["alpha"]["visible_border_fraction"] = _rounded_fraction(
                    visible_border, border_total
                )
                report["alpha"]["opaque_border_fraction"] = _rounded_fraction(
                    opaque_border, border_total
                )

                if transparent_pixels and _rounded_fraction(
                    transparent_pixels, total_pixels
                ) < 0.05:
                    report["warnings"].append(
                        "Less than 5% of the canvas is fully transparent; inspect for a residual background panel."
                    )
                if visible_border and _rounded_fraction(visible_border, border_total) > 0.1:
                    report["warnings"].append(
                        "More than 10% of border pixels are visible; inspect for clipping or a background rectangle."
                    )
                if translucent_pixels == 0:
                    report["warnings"].append(
                        "No partially transparent edge pixels were found; inspect antialiasing at high zoom."
                    )

            if image_format.upper() != "PNG":
                report["errors"].append("The file is not encoded as PNG.")
            if source_mode != "RGBA":
                report["errors"].append(
                    f"The source mode is {source_mode}, not the required RGBA mode."
                )
            if alpha_declared and not checks["has_fully_transparent_pixels"]:
                report["errors"].append(
                    "The canvas contains no fully transparent pixels."
                )
            if alpha_declared and not checks["has_visible_pixels"]:
                report["errors"].append("The canvas is completely transparent and blank.")

            required_checks = (
                "format_is_png",
                "source_mode_is_rgba",
                "alpha_channel_present",
                "has_fully_transparent_pixels",
                "has_visible_pixels",
                "canvas_is_not_fully_opaque",
            )
            report["passed"] = all(bool(checks.get(name)) for name in required_checks)
            return report
    except (OSError, UnidentifiedImageError) as exc:
        report["errors"].append(f"Unable to decode image: {exc}")
        return report


def _human_report(report: dict[str, Any]) -> str:
    status = "PASS" if report["passed"] else "FAIL"
    lines = [f"[{status}] {report['path']}"]
    file_info = report.get("file")
    if file_info:
        lines.append(
            "  file: {format}, {source_mode}, {width}x{height}".format(**file_info)
        )
    for name, passed in report.get("checks", {}).items():
        lines.append(f"  {'ok' if passed else 'not ok'}: {name}")
    for error in report.get("errors", []):
        lines.append(f"  error: {error}")
    for warning in report.get("warnings", []):
        lines.append(f"  warning: {warning}")
    lines.append("  limitations:")
    lines.extend(f"    - {item}" for item in report["limitations"])
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Conservatively validate PNG/RGBA alpha properties."
    )
    parser.add_argument("images", nargs="+", help="Image path(s) to inspect")
    parser.add_argument(
        "--json", action="store_true", help="Emit machine-readable JSON"
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    reports = [inspect_png(path) for path in args.images]
    if args.json:
        payload: Any = reports[0] if len(reports) == 1 else reports
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("\n\n".join(_human_report(report) for report in reports))
    return 0 if all(report["passed"] for report in reports) else 1


if __name__ == "__main__":
    sys.exit(main())
