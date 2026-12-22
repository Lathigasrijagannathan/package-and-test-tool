import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "src" / "invoice_tool.py"

class InvoiceToolTests(unittest.TestCase):
    def run_tool(self, filename):
        return subprocess.run(
            [sys.executable, str(TOOL), str(ROOT / filename)],
            capture_output=True, text=True
        )

    def test_normal_records(self):
        result = self.run_tool("practice-data.csv")
        self.assertEqual(result.returncode, 0)
        self.assertIn("VALIDATION PASSED: 160 records", result.stdout)

    def test_empty_file(self):
        result = self.run_tool("test-data/empty-data.csv")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Input file is empty.", result.stdout)

    def test_duplicate_records(self):
        result = self.run_tool("test-data/duplicate-data.csv")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Duplicate invoice_id", result.stdout)

if __name__ == "__main__":
    unittest.main(verbosity=2)
