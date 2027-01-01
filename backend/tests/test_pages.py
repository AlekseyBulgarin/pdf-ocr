import unittest

from app.services.pages import page_snapshot


class PageTest(unittest.TestCase):
    def test_half_steps(self):
        for step, expected in [(0.5, (0, 0.25)), (1, (1, 0.5)), (1.5, (1, 0.75)), (2, (2, 1))]:
            page, progress = page_snapshot(step, 2)
            self.assertIsInstance(page, int)
            self.assertEqual((page, progress), expected)

    def test_bounds(self):
        self.assertEqual(page_snapshot(1, 0), (0, 0))
        self.assertEqual(page_snapshot(3, 2), (2, 1))
        self.assertEqual(page_snapshot(-1, 2), (0, 0))
