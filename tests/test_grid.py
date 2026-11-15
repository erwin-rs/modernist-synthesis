"""Geometric invariants for the optional content-neutral guide helper."""
import importlib.util
from pathlib import Path
import tempfile
import unittest
import xml.etree.ElementTree as ET

SCRIPT = Path(__file__).resolve().parents[1] / "skills/modernist-synthesis/scripts/poster_grid.py"
SPEC = importlib.util.spec_from_file_location("poster_grid", SCRIPT)
grid = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(grid)


class GridTests(unittest.TestCase):
    def test_spans_fit_canvas_in_every_orientation(self):
        for width, height in [(200, 200), (200, 1600), (1600, 200),
                              (1080, 1350), (1920, 1080), (1024, 1024)]:
            for columns in [1, 4, 6, 12]:
                for rows in [0, 1, 6]:
                    with self.subTest(width=width, height=height, cols=columns, rows=rows):
                        result = grid.make_grid(width, height, columns, rows)
                        for axis, extent, count in [("columns", width, columns),
                                                    ("rows", height, rows)]:
                            spans = result[axis]
                            self.assertEqual(len(spans), count)
                            if spans:
                                self.assertAlmostEqual(spans[0]["start"], result["margin"], places=3)
                                self.assertAlmostEqual(spans[-1]["end"], extent-result["margin"], places=3)
                            for i, span in enumerate(spans):
                                self.assertGreater(span["end"], span["start"])
                                self.assertGreaterEqual(span["start"], 0)
                                self.assertLessEqual(span["end"], extent)
                                if i:
                                    self.assertGreaterEqual(span["start"], spans[i-1]["end"])

    def test_rejects_invalid_or_unusable_geometry(self):
        for change in [{"cols": 0}, {"cols": -1}, {"rows": -1},
                       {"margin": 0.5}, {"margin": float("nan")},
                       {"gutter": float("inf")}, {"cols": 1000}, {"width": 0}]:
            with self.subTest(change=change):
                arguments = {"width": 1080, "height": 1350, **change}
                with self.assertRaises(ValueError):
                    grid.make_grid(**arguments)

    def test_svg_is_valid_and_has_expected_canvas(self):
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "guides.svg"
            grid.svg_guides(grid.make_grid(1920, 1080, 12, 6), output)
            root = ET.parse(output).getroot()
            self.assertEqual(root.attrib["viewBox"], "0 0 1920 1080")
            self.assertTrue(root.findall("{http://www.w3.org/2000/svg}rect"))


if __name__ == "__main__":
    unittest.main()
