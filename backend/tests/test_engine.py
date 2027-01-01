"""Integration check for the OCR engine, independent of PostgreSQL."""
import subprocess
import tempfile
import unittest
from pathlib import Path

import ocrmypdf
from PIL import Image, ImageDraw, ImageFont

from app.services.options import ocr_options


def read_text(path):
    return subprocess.check_output(["pdftotext", str(path), "-"], text=True).strip()


class EngineTest(unittest.TestCase):
    def test_searchable_pdf(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "scan.pdf"
            image = Image.new("RGB", (1800, 900), "white")
            font = ImageFont.truetype("DejaVuSans.ttf", 90)
            ImageDraw.Draw(image).text((140, 320), "DOCUMENT TEST", fill="black", font=font)
            image.save(source, resolution=300)
            self.assertEqual(read_text(source), "")
            for mode in ("force_ocr", "redo_ocr", "skip_text"):
                with self.subTest(mode=mode):
                    output = Path(tmp) / f"{mode}.pdf"
                    options = ocr_options("eng", mode, True, 0)
                    ocrmypdf.ocr(source, output, jobs=1, progress_bar=False, **options)
                    self.assertIn("DOCUMENT TEST", " ".join(read_text(output).split()))
