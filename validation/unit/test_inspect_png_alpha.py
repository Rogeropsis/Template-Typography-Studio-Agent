from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path

from PIL import Image


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = (
    PROJECT_ROOT
    / "skill"
    / "template-typography-studio"
    / "scripts"
    / "inspect_png_alpha.py"
)
SPEC = importlib.util.spec_from_file_location("inspect_png_alpha", SCRIPT_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class InspectPngAlphaTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_valid_rgba_with_transparent_background_passes(self) -> None:
        path = self.root / "valid.png"
        image = Image.new("RGBA", (20, 20), (0, 0, 0, 0))
        for x in range(5, 15):
            for y in range(5, 15):
                image.putpixel((x, y), (255, 128, 0, 255))
        image.save(path)

        report = MODULE.inspect_png(path)

        self.assertTrue(report["passed"])
        self.assertEqual(report["file"]["source_mode"], "RGBA")
        self.assertEqual(report["alpha"]["minimum"], 0)
        self.assertEqual(report["alpha"]["maximum"], 255)

    def test_opaque_rgba_canvas_fails(self) -> None:
        path = self.root / "opaque.png"
        Image.new("RGBA", (12, 12), (255, 255, 255, 255)).save(path)

        report = MODULE.inspect_png(path)

        self.assertFalse(report["passed"])
        self.assertFalse(report["checks"]["has_fully_transparent_pixels"])

    def test_rgb_png_fails_rgba_and_alpha_checks(self) -> None:
        path = self.root / "rgb.png"
        Image.new("RGB", (12, 12), (255, 255, 255)).save(path)

        report = MODULE.inspect_png(path)

        self.assertFalse(report["passed"])
        self.assertFalse(report["checks"]["source_mode_is_rgba"])
        self.assertFalse(report["checks"]["alpha_channel_present"])

    def test_fully_transparent_blank_canvas_fails(self) -> None:
        path = self.root / "blank.png"
        Image.new("RGBA", (12, 12), (0, 0, 0, 0)).save(path)

        report = MODULE.inspect_png(path)

        self.assertFalse(report["passed"])
        self.assertFalse(report["checks"]["has_visible_pixels"])

    def test_palette_transparency_is_detected_but_not_claimed_as_rgba(self) -> None:
        path = self.root / "palette.png"
        image = Image.new("P", (12, 12), 0)
        image.putpalette([0, 0, 0, 255, 128, 0] + [0, 0, 0] * 254)
        image.info["transparency"] = 0
        for x in range(4, 8):
            for y in range(4, 8):
                image.putpixel((x, y), 1)
        image.save(path, transparency=0)

        report = MODULE.inspect_png(path)

        self.assertFalse(report["passed"])
        self.assertTrue(report["checks"]["alpha_channel_present"])
        self.assertFalse(report["checks"]["source_mode_is_rgba"])

    def test_edge_contact_is_reported_as_warning_not_hidden(self) -> None:
        path = self.root / "edge.png"
        image = Image.new("RGBA", (20, 20), (0, 0, 0, 0))
        for y in range(6, 14):
            image.putpixel((0, y), (255, 128, 0, 255))
        image.save(path)

        report = MODULE.inspect_png(path)

        self.assertTrue(report["passed"])
        self.assertTrue(any("canvas edge" in item for item in report["warnings"]))

    def test_missing_pillow_returns_an_explicit_unavailable_report(self) -> None:
        path = self.root / "valid-file.png"
        Image.new("RGBA", (12, 12), (0, 0, 0, 0)).save(path)
        original_image = MODULE.Image
        original_error = MODULE.PILLOW_IMPORT_ERROR

        try:
            MODULE.Image = None
            MODULE.PILLOW_IMPORT_ERROR = ImportError("simulated missing Pillow")
            report = MODULE.inspect_png(path)
        finally:
            MODULE.Image = original_image
            MODULE.PILLOW_IMPORT_ERROR = original_error

        self.assertFalse(report["passed"])
        self.assertEqual(report["checks"], {})
        self.assertTrue(any("Pillow is required" in item for item in report["errors"]))


if __name__ == "__main__":
    unittest.main()
