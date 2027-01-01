def page_snapshot(steps: float, total: int) -> tuple[int, float]:
    """OCRmyPDF reports half a step before grafting each page and half after."""
    if total <= 0:
        return 0, 0.0
    completed = min(max(steps, 0), total)
    return int(completed), completed / total
