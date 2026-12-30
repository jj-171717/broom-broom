"""Independent numeric expectations. These do not execute Unity code."""
import math
import unittest


class MotionReferenceTests(unittest.TestCase):
    def test_signed_phase_across_frame_rates(self):
        for rate in (30, 60, 120):
            radius = .34
            step = 10 / rate
            phases = [math.degrees(step / radius) for tick in range(rate)]
            self.assertAlmostEqual(sum(phases), 1685.16998568, places=5)
            self.assertAlmostEqual(sum(phases + [-value for value in phases]), 0)

    def test_quarter_turn(self):
        for sign in (-1, 1):
            distance = sign * math.pi * .34 / 2
            self.assertAlmostEqual(math.degrees(distance / .34), sign * 90)

    def test_turn_geometry(self):
        wheelbase = 2.68
        track = 1.6
        turn_radius = 6
        inner = math.atan(wheelbase / (turn_radius - track / 2))
        outer = math.atan(wheelbase / (turn_radius + track / 2))
        self.assertGreater(inner, outer)
        self.assertAlmostEqual(1 / math.tan(outer) - 1 / math.tan(inner), track / wheelbase)

    def test_sightline(self):
        reaction_metres = 30
        braking_metres = (30**2 - 15**2) / (2 * 6)
        self.assertEqual(reaction_metres + braking_metres, 86.25)
