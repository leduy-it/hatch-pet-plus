import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from PIL import Image

VALIDATOR = Path(__file__).resolve().parents[1] / "scripts" / "validate_atlas.py"
CELL_WIDTH, CELL_HEIGHT = 192, 208
FRAME_COUNTS = (6, 8, 8, 4, 5, 8, 6, 6, 6, 8, 8)


class ValidateAtlasTest(unittest.TestCase):
    def run_validator(self, missing_cell=None):
        with tempfile.TemporaryDirectory() as temporary_directory:
            atlas = Image.new("RGBA", (8 * CELL_WIDTH, 11 * CELL_HEIGHT))
            frame = Image.new("RGBA", (20, 20), (40, 70, 130, 255))
            for row, frame_count in enumerate(FRAME_COUNTS):
                for column in range(frame_count):
                    if (row, column) != missing_cell:
                        atlas.paste(frame, (column * CELL_WIDTH + 30, row * CELL_HEIGHT + 30))
            path = Path(temporary_directory) / "atlas.webp"
            atlas.save(path, lossless=True)
            result = subprocess.run(
                [sys.executable, str(VALIDATOR), str(path), "--require-v2"],
                capture_output=True,
                text=True,
            )
        return result.returncode, json.loads(result.stdout)

    def test_accepts_v2_atlas_using_idle_as_neutral(self):
        status, report = self.run_validator()
        self.assertEqual(status, 0, report["errors"])
        self.assertTrue(report["ok"])

    def test_rejects_missing_required_jump_frame(self):
        status, report = self.run_validator(missing_cell=(4, 0))
        self.assertEqual(status, 1)
        self.assertEqual(report["errors"], ["jumping row 4 column 0 is empty or too sparse (0 pixels)"])


if __name__ == "__main__":
    unittest.main()
