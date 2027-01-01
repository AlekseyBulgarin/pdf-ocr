"""Build OCRmyPDF arguments without importing the database or worker."""


def ocr_options(language: str, mode: str, deskew: bool, optimize: int) -> dict:
    if mode not in ("force_ocr", "skip_text", "redo_ocr"):
        raise ValueError(f"Unknown OCR mode: {mode}")
    return {
        "language": language.split("+"),
        "output_type": "pdfa",
        "optimize": optimize,
        # OCRmyPDF requires lossless reconstruction when replacing an OCR layer.
        "deskew": deskew and mode != "redo_ocr",
        "use_threads": True,
        mode: True,
    }
