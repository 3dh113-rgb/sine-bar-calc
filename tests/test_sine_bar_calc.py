#!/usr/bin/env python3
"""Tests for sine_bar_calc."""

from __future__ import annotations

import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sine_bar_calc import angle_from_height, height_from_angle, main


class TestSine(unittest.TestCase):
    def test_30_deg(self):
        # sin(30°)=0.5
        self.assertAlmostEqual(height_from_angle(100.0, 30.0), 50.0)

    def test_roundtrip(self):
        L = 200.0
        for ang in (0.0, 5.0, 15.0, 30.0, 45.0, 60.0):
            h = height_from_angle(L, ang)
            self.assertAlmostEqual(angle_from_height(L, h), ang, places=10)

    def test_bad_angle(self):
        with self.assertRaises(ValueError):
            height_from_angle(100.0, 91.0)

    def test_height_too_large(self):
        with self.assertRaises(ValueError):
            angle_from_height(100.0, 101.0)

    def test_bad_length(self):
        with self.assertRaises(ValueError):
            height_from_angle(0.0, 10.0)


class TestCLI(unittest.TestCase):
    def test_height(self):
        self.assertEqual(main(["--length", "100", "--angle-deg", "30"]), 0)

    def test_angle(self):
        self.assertEqual(main(["--length", "100", "--height", "50"]), 0)


if __name__ == "__main__":
    unittest.main()
