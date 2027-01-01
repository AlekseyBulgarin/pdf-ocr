import unittest

from app.services.options import ocr_options


class OptionsTest(unittest.TestCase):
    def test_redo_requires_lossless_reconstruction(self):
        opts = ocr_options("rus+eng", "redo_ocr", True, 2)
        self.assertFalse(opts["deskew"])
        self.assertTrue(opts["redo_ocr"])
        self.assertEqual(opts["language"], ["rus", "eng"])

    def test_other_modes_keep_deskew_choice(self):
        for mode in ("skip_text", "force_ocr"):
            for deskew in (True, False):
                opts = ocr_options("eng", mode, deskew, 0)
                self.assertEqual(opts["deskew"], deskew)
                self.assertTrue(opts[mode])
                self.assertEqual(opts["optimize"], 0)

    def test_unknown_mode_is_not_silently_substituted(self):
        with self.assertRaises(ValueError):
            ocr_options("eng", "invalid", True, 1)
