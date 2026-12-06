import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class FarmMonitorTest(unittest.TestCase):
    def test_sample_produces_committed_report(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "report.json"
            subprocess.run(
                [sys.executable, str(ROOT / "farm_monitor.py"), "--output", str(output)],
                check=True, capture_output=True, text=True,
            )
            result = json.loads(output.read_text(encoding="utf-8"))
            expected = json.loads((ROOT / "output" / "field_report.json").read_text(encoding="utf-8"))
            self.assertEqual(result, expected)
            self.assertEqual([field["moisture_flag"] for field in result["fields"]], ["low", "normal"])
            self.assertEqual([field["forecast"]["rainfall_mm_next_24h"] for field in result["fields"]], [2, 12])

    def test_invalid_input_fails_without_writing_report(self):
        with tempfile.TemporaryDirectory() as directory:
            input_path = Path(directory) / "input.json"
            output = Path(directory) / "report.json"
            for field in (
                {"name": "Field", "location": "North Farm", "soil_moisture_percent": 101},
                {"name": "Field", "location": "Unknown", "soil_moisture_percent": 50},
            ):
                with self.subTest(field=field):
                    input_path.write_text(json.dumps({"fields": [field]}), encoding="utf-8")
                    result = subprocess.run(
                        [sys.executable, str(ROOT / "farm_monitor.py"), "--input", str(input_path), "--output", str(output)],
                        capture_output=True, text=True,
                    )
                    self.assertNotEqual(result.returncode, 0)
                    self.assertIn("error:", result.stderr)
                    self.assertFalse(output.exists())


if __name__ == "__main__":
    unittest.main()
