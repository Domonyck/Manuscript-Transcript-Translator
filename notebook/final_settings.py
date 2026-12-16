"""Shared paths for the final three-page experiment."""
import os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_PAGES = ("735771", "Scan_20250423", "Scan_20250426")
PAGE_IDS = tuple(p.strip() for p in os.environ.get("MANUSCRIPT_PAGES", ",".join(DEFAULT_PAGES)).split(",") if p.strip())
if not PAGE_IDS or len(set(PAGE_IDS)) != len(PAGE_IDS) or any(p not in DEFAULT_PAGES for p in PAGE_IDS):
    raise ValueError(f"MANUSCRIPT_PAGES must contain distinct scan IDs from {DEFAULT_PAGES}")
OUTPUT_ROOT = ROOT / "outputs" / "Final Translation"
HISTORICAL_DIR = ROOT / "data" / "historical_spanish"


def page_dir(page_id):
    return OUTPUT_ROOT / page_id
