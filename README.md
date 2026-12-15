# Preserving Archival Heritage: Spanish Manuscript to English Pipeline

CSEC.303 Midterm Project, Phase 1 prototype (Ateneo de Naga University).
Authors: Francine Angela Elopre, Dominique Valencia.

The prototype takes a scanned Philippine-American War page and runs three stages:

1. **Preprocessing** (OpenCV): local paper whitening, stroke contrast, deskew, a binary ink mask, and an edge preview.
2. **Text recognition**: line segmentation, then Tesseract (OCR) and TrOCR (HTR), scored with CER/WER.
3. **Translation**: Marian `Helsinki-NLP/opus-mt-es-en`, sentence chunking and an archival glossary calibrated on labeled examples.

Each stage is one Jupyter notebook, and each reads the files the previous one saved.

## Folder layout

```
Project Midterms/
├── data/
│   ├── 735771.png                  # input scan
│   └── ground_truth/sample.txt     # manual transcription, one line per manuscript line
├── notebook/
│   ├── preprocessing.ipynb         # Stage 1
│   ├── text_recognitionv3.ipynb    # Stage 2 (the version that produced the reported results)
│   └── translation.ipynb           # Stage 3
└── outputsv2/                      # created automatically
    ├── processed_images/
    ├── recognition/
    └── translation/
```

`text_recognition.ipynb` and `text_recognitionv2.ipynb` are earlier versions; use **v3**.
Run the notebooks from either the project root or `notebook/`; they find `data/` and `outputsv2/` on their own.

## Requirements

### Programs
| Program | Notes |
|---|---|
| Python 3.10+ | With Jupyter (`pip install notebook`). |
| **Tesseract OCR 5.x** with the **Spanish** data (`spa`) | A separate program, not a pip package. Results here used 5.3.4. |
| GPU (optional) | TrOCR ran on CUDA in the reported results. It also works on CPU, only slower. |

Install Tesseract with Spanish data:
- **Windows:** UB Mannheim installer; tick *Spanish* under additional language data. If Python cannot find it, uncomment the `tesseract_cmd` line in Step 1 of the recognition notebook.
- **macOS:** `brew install tesseract tesseract-lang`
- **Ubuntu/Debian:** `sudo apt install tesseract-ocr tesseract-ocr-spa`

Check it with `tesseract --list-langs`; `spa` must be listed.

### Python libraries
| Library | Used for | Stage |
|---|---|---|
| `opencv-python` | all image processing (results used OpenCV 5.0.0) | 1, 2 |
| `numpy` | image arrays | 1, 2, 3 |
| `matplotlib` | figures | 1, 2, 3 |
| `pytesseract` | Python wrapper for Tesseract | 1 (optional check), 2 |
| `pillow` | line cropping | 2 |
| `pandas` | result tables and CSVs | 2, 3 |
| `jiwer` | CER and WER | 2 |
| `torch`, `transformers` | TrOCR and Marian models | 2, 3 |
| `sentencepiece`, `sacremoses` | Marian tokenizer | 3 |
| `sacrebleu` | BLEU and chrF | 3 |

One-line install:

```bash
pip install opencv-python numpy matplotlib pillow pandas pytesseract jiwer \
            "torch>=2.6" "transformers>=4.48,<5" sentencepiece sacremoses sacrebleu notebook
```

The notebooks also contain `%pip install` cells that do this for you.

### Internet and disk
Internet is needed **once**, to download the models: TrOCR `microsoft/trocr-base-handwritten` (about 1.3 GB) and Marian `Helsinki-NLP/opus-mt-es-en` (about 300 MB).

## Step-by-step

### Step 1: `preprocessing.ipynb`

Run all cells on `data/735771.png` or set `IMAGE_PATH` for another scan. Stage 2 reads
`outputsv2/processed_images/05_deskewed.png` (whitened grayscale) and `07_final.png`
(binary ink). Inspect `08_edges.png` for letter outlines. The original Phase 1 runs are in
`outputs/`.

### Step 2: `text_recognitionv3.ipynb`

Install Tesseract with Spanish data (`spa`), then run all cells. The bundled typewritten scan
uses Tesseract page layout for line boxes. For handwriting, try `LINE_LAYOUT = "components"`
and enable `RUN_HTR` to compare TrOCR. The bundled TrOCR model was trained on English handwriting.

Text, line crops, and CER/WER are in `outputsv2/recognition/`. For the bundled sample,
`preprocessing_comparison.csv` uses the same Tesseract settings for the Phase 1 and revised
images. When you switch scans, set `GROUND_TRUTH_PATH` to the matching Spanish transcription
and set `COMPARE_SAMPLE_BASELINE = False`.

### Step 3: `translation.ipynb`

After Stage 2, run all cells. The notebook compares passage and sentence translation, archival
vocabulary normalization, and beam settings using eight labeled examples. It chooses a sentence
configuration, translates each available transcription, and records the text, individual segments,
glossary changes, and trial scores in `outputsv2/translation/`. The trials tune inference settings
with the pretrained Marian model. Add reviewed examples and glossary entries for other collections.

Set `REFERENCE_PATH` to an independent English translation of the same page to enable
manuscript-level BLEU/chrF++. Scores in `trials.csv` apply to the labeled examples.

## Troubleshooting

| Problem | Fix |
|---|---|
| `tesseract is not installed or it's not in your PATH` | Install Tesseract and add it to PATH, or set `pytesseract.pytesseract.tesseract_cmd`. |
| Spanish language data is missing | Install `spa` and verify it with `tesseract --list-langs`. |
| `Could not read ... 07_final.png` | Run Stage 1 first. |
| `NO GROUND TRUTH LOADED` | Create `data/ground_truth/sample.txt`, one line per manuscript line, with accents. |
| TrOCR or Marian fails to load | Check internet and that `torch`, `transformers`, `sentencepiece` are installed. |
| TrOCR is slow | Use a GPU, or set `HTR_MODEL = "microsoft/trocr-small-handwritten"`. |

## Citing the LaTeX report

`main.tex` is the project report and `references.bib` holds the same eight references. `main.tex` currently uses an inline `thebibliography`. To use the `.bib` file instead, replace that block with:

```latex
\bibliographystyle{IEEEtran}
\bibliography{references}
```

then run `pdflatex`, `bibtex`, `pdflatex`, `pdflatex`.
