import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))


class FitOutputTest(unittest.TestCase):
    def test_never_overwrites_the_input(self):
        from fit_reference import fit_path
        for name in ("points.json", "alpine_landmarks.json", "alpine_fit.json"):
            self.assertNotEqual(fit_path(Path(name)), Path(name))
