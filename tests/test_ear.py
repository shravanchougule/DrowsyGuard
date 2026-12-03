"""Unit tests for DrowsyGuard Phase 4 EAR and drowsiness decision logic.

Run from the project root:
    python3 -m unittest discover -s tests -v

These tests do not open a webcam or play an alarm. Importing the Phase 4
module still requires its normal Python dependencies (OpenCV, MediaPipe,
NumPy); install requirements before running the suite.
"""
import unittest

import phase4_drowsiness_alert as app


class EyeAspectRatioTests(unittest.TestCase):
    def test_euclidean_distance(self):
        self.assertAlmostEqual(app.euclidean_distance((0, 0), (3, 4)), 5.0)

    def test_calculate_ear_for_symmetric_open_eye(self):
        # Horizontal distance = 10; each vertical distance = 4.
        points = [(0, 0), (2, 2), (8, 2), (10, 0), (8, -2), (2, -2)]
        self.assertAlmostEqual(app.calculate_ear(points), 0.4, places=6)

    def test_calculate_ear_for_narrow_eye(self):
        # Horizontal distance = 10; each vertical distance = 1.
        points = [(0, 0), (2, 0.5), (8, 0.5), (10, 0), (8, -0.5), (2, -0.5)]
        self.assertAlmostEqual(app.calculate_ear(points), 0.1, places=6)

    def test_zero_horizontal_width_returns_zero(self):
        points = [(1, 1), (1, 2), (1, 3), (1, 1), (1, 0), (1, -1)]
        self.assertEqual(app.calculate_ear(points), 0.0)


class DrowsinessDecisionTests(unittest.TestCase):
    def test_open_eye_value_does_not_trigger(self):
        self.assertFalse(app.is_drowsiness_detected(0.30, 3.0))

    def test_low_ear_before_duration_does_not_trigger(self):
        self.assertFalse(app.is_drowsiness_detected(0.10, 1.49))

    def test_low_ear_at_duration_boundary_triggers(self):
        self.assertTrue(app.is_drowsiness_detected(0.10, 1.50))

    def test_low_ear_after_duration_triggers(self):
        self.assertTrue(app.is_drowsiness_detected(0.10, 1.80))

    def test_ear_equal_to_threshold_does_not_trigger(self):
        # The application uses a strict less-than comparison for EAR.
        self.assertFalse(
            app.is_drowsiness_detected(app.EAR_THRESHOLD, app.CLOSED_EYE_DURATION)
        )

    def test_duration_equal_to_boundary_is_inclusive(self):
        self.assertTrue(
            app.is_drowsiness_detected(
                app.EAR_THRESHOLD - 0.01, app.CLOSED_EYE_DURATION
            )
        )


if __name__ == "__main__":
    unittest.main()
