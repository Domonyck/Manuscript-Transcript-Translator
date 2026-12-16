# Preserving Archival Heritage: Spanish Manuscript to English Pipeline

CSEC.303 project (Ateneo de Naga University). Authors: Francine Angela Elopre, Dominique Valencia.

## Final experiment (pipeline v3)

The same three-stage Python/OpenCV pipeline now processes **three independent scan files** rather than just the initial example. Two scans are adjacent portions of related archival material, so this is a three-page robustness check, not three independent document collections.

| Scan | Role |
|---|---|
| `data/735771.png` | Original preliminary sample |
| `data/Scan_20250423.png` | Additional test page |
| `data/Scan_20250426.png` | Additional test page, more degraded typewritten material |

Run the notebooks in order from the repository root or `notebook/`:

1. `notebook/preprocessing.ipynb` – same OpenCV local whitening, contrast, deskew, thresholds and edge detection as v2; executes for all three scans.
2. `notebook/text_recognitionv3.ipynb` – Tesseract Spanish + English, original grayscale/binarized full-page and per-line methods, plus two less aggressive full-page variants (raw grayscale and illumination-normalized). The historical vocabulary is provided as `--user-words`. Each page preserves raw OCR variants and line evidence. Optional TrOCR is off by default.
3. `notebook/translation.ipynb` – same pretrained `Helsinki-NLP/opus-mt-es-en` Marian model, with inference settings selected on published historical Spanish/English pairs. Language-run detection retains existing English; sentence joining handles wrapped words and glossary changes are logged. Each scan's alternatives are translated separately.

### Historical dataset

`data/historical_spanish/` contains 7,861 period Spanish word forms derived from 244,306 alphabetic tokens in José Rizal's *Noli me tángere* (1887; digitized 1901 annotated Spanish edition) and *El Filibusterismo* (1891). It also includes eight explicitly aligned chapter-I passages paired with Charles E. Derbyshire's early-20th-century English translations. The dataset is used for OCR lexical hints and inference calibration, not to retrain Marian. See [source information and rebuild instructions](data/historical_spanish/README.md).

### Final output organization

```
outputs/Final Translation/
├── 735771/
│   ├── processed_images/     # per-step images
│   ├── recognition/           # OCR transcripts, diagnostics and line crops
│   └── translation/           # primary_english.txt, alternative translations and segment CSVs
├── Scan_20250423/              # same three subdirectories
├── Scan_20250426/              # same three subdirectories
├── historical_calibration_trials.csv
├── historical_calibration_examples.csv
├── historical_spanish_user_words.txt
├── recognition_summary.csv
└── translation_summary.csv
```

The `primary_english.txt` output uses the full-page OCR variant with the highest character-weighted word confidence among candidates retaining at least 80% of the maximum recognized character count. This is a diagnostic heuristic, not measured accuracy. Compare alternate translations and the scan, especially for the degraded third page. English passages are retained as recognized, so OCR errors in those passages may remain. Original v1 `outputs/` files and the `outputsv2 (Preliminary Experimental Results)/` files remain unchanged. No ground-truth graphs are produced in the final run. Ground-truth metrics are off by default; if intentionally enabled in the notebook, references must belong to the same scan (`sample.txt` for the original, `<scan_id>.txt` for another scan; independent English references use `_en.txt`).

The historical calibration examples are separate from these pages, but a small literary sample is not a military/administrative manuscript benchmark. BLEU/chrF++ are calibration scores, not page translation accuracy. A historical lexicon and inference tuning do not guarantee faithful recognition; expert review of names, military terms, dates, and unclear text remains necessary.

### Requirements

- Python 3.10+ and Jupyter.
- Tesseract 5.x with **both** `spa` and `eng` language data (the recognition stage verifies this).
- Internet on first run to fetch the pretrained Marian model. The checked-in historical lexicon and pairs work offline; rebuilding the corpus requires internet. CUDA is optional.

```bash
pip install notebook opencv-python numpy matplotlib pillow pandas pytesseract jiwer \
  'torch>=2.6' 'transformers>=4.48,<5' sentencepiece sacremoses sacrebleu langdetect
```

Install Tesseract separately. Ubuntu/Debian: `sudo apt install tesseract-ocr tesseract-ocr-spa tesseract-ocr-eng`; Windows: UB Mannheim installer with Spanish and English languages; macOS: `brew install tesseract tesseract-lang`. Check with `tesseract --list-langs`. The `%pip` cells cover each notebook's Python libraries. If enabled, optional TrOCR requires the appropriate model and PyTorch/Transformers installed.

By default each notebook runs all three pages. To limit a run, set `MANUSCRIPT_PAGES` to a comma-separated list of valid page IDs before launching Jupyter (`735771,Scan_20250423`, for example); use the same setting for each stage. All outputs are written beneath `outputs/Final Translation/` only.

## Reproducibility

The original manuscript report (`Main_Paper_Revised.tex`, `Main Paper.pdf`) and preliminary outputs are retained; the present branch changes the notebook and final experimental outputs only. See `data/historical_spanish/README.md` for exact corpus provenance.

For convenient GitHub delivery, the complete generated visual evidence for the two new scans is kept in lossless per-scan ZIP files, with final binarized and outline PNG previews directly browsable. Each scan's line-crop/segmentation evidence is also archived; see [Final Translation outputs](outputs/Final%20Translation/README.md) for extraction and results. Rerunning writes all intermediate PNGs directly.
