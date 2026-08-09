from __future__ import annotations

import importlib.util
import tempfile
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_PATH = (
    PROJECT_ROOT
    / "skill"
    / "template-typography-studio"
    / "scripts"
    / "init_task_workspace.py"
)
SPEC = importlib.util.spec_from_file_location("init_task_workspace", SCRIPT_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class InitTaskWorkspaceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name) / "template-typography-studio-agent"
        marker = self.root / MODULE.SKILL_MARKER
        marker.parent.mkdir(parents=True)
        marker.write_text("---\nname: template-typography-studio\n---\n", encoding="utf-8")

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def test_creates_shared_references_and_classified_task_directories(self) -> None:
        result = MODULE.create_task_workspace(self.root, "海报标题")

        self.assertEqual(result["task_number"], 1)
        self.assertEqual(Path(result["task_directory"]).name, "任务001_海报标题")
        self.assertTrue((self.root / "work" / MODULE.A_FOLDER_NAME).is_dir())
        self.assertTrue((self.root / "work" / MODULE.B_FOLDER_NAME).is_dir())
        for name in MODULE.TASK_SUBDIRS:
            self.assertTrue((Path(result["task_directory"]) / name).is_dir())

    def test_automatic_numbering_skips_existing_task_numbers(self) -> None:
        work_root = self.root / "work"
        work_root.mkdir()
        (work_root / "任务003_已有任务").mkdir()

        result = MODULE.create_task_workspace(self.root, "新任务")

        self.assertEqual(result["task_number"], 4)
        self.assertEqual(Path(result["task_directory"]).name, "任务004_新任务")

    def test_task_name_cannot_escape_the_work_directory(self) -> None:
        result = MODULE.create_task_workspace(self.root, "../危险:名称")
        task_dir = Path(result["task_directory"])

        self.assertEqual(task_dir.parent, (self.root / "work").resolve())
        self.assertNotIn("..", task_dir.name)
        self.assertNotIn(":", task_dir.name)

    def test_explicit_duplicate_task_number_is_rejected(self) -> None:
        MODULE.create_task_workspace(self.root, "第一项", task_number=7)

        with self.assertRaisesRegex(ValueError, "already exists"):
            MODULE.create_task_workspace(self.root, "第一项", task_number=7)

    def test_invalid_package_root_is_rejected_before_creating_work(self) -> None:
        invalid_root = Path(self.temp_dir.name) / "not-an-agent"
        invalid_root.mkdir()

        with self.assertRaisesRegex(ValueError, "missing"):
            MODULE.create_task_workspace(invalid_root, "测试")

        self.assertFalse((invalid_root / "work").exists())


if __name__ == "__main__":
    unittest.main()

