# Preserving Archival Heritage: Spanish Manuscript to English Pipeline

CSEC.303 — Ateneo de Naga University  
Francine Angela Elopre and Dominique Valencia

This guide covers the **improve-manuscript-pipeline-v3** final experiment and the accompanying ACM-format manuscript. The notebooks and final experiment files are from the existing v3 project; this source bundle contains the manuscript and its referenced figures, not a separate copy of the executable notebooks.

## 1. Requirements

- Python 3.10 or newer, Jupyter Notebook, and pip.
- Tesseract OCR 5.x, with both Spanish (spa) and English (eng) language data. The archived final run used Tesseract 5.5.0 and OpenCV 5.1.0.
- Internet access on the first translation run to download the pretrained Helsinki-NLP/opus-mt-es-en checkpoint. The supplied historical corpus files do not need to be downloaded again.
- CPU execution is supported (and was used for the saved final run); CUDA is optional.

Install Tesseract **separately** from Python:

| Platform | Installation |
|---|---|
| Ubuntu/Debian | sudo apt update && sudo apt install tesseract-ocr tesseract-ocr-spa tesseract-ocr-eng |
| macOS (Homebrew) | brew install tesseract tesseract-lang |
| Windows | Install Tesseract using the UB Mannheim Windows installer, including the Spanish and English languages. Add the installation directory to PATH. |

Verify from a terminal:

    tesseract --version
    tesseract --list-langs

The language list must contain both spa and eng. On Windows, if Tesseract is not on PATH, configure pytesseract.pytesseract.tesseract_cmd in the recognition notebook using the commented example.

## 2. Python environment

Open a terminal in an existing local copy of the v3 project (the directory containing notebook/, data/, and outputs/). Create an isolated virtual environment:

    python -m venv .venv

Activate it:

- Linux/macOS: source .venv/bin/activate
- Windows PowerShell: .\.venv\Scripts\Activate.ps1

Install the Python requirements:

    python -m pip install --upgrade pip
    python -m pip install notebook opencv-python numpy matplotlib pillow pandas pytesseract jiwer "torch>=2.6" "transformers>=4.48,<5" sentencepiece sacremoses sacrebleu langdetect

The notebooks also have dependency installation cells. Use the same Python kernel for every stage. Exact OCR and translation results can vary with package/model versions, language data, and platform.

## 3. Required inputs

The project root should contain:

    data/
      735771.png
      Scan_20250423.png
      Scan_20250426.png
      historical_spanish/
        period_word_frequencies.tsv
        translation_calibration.csv
        build_lexicon.py
        README.md
    notebook/
      final_settings.py
      preprocessing.ipynb
      text_recognitionv3.ipynb
      translation.ipynb

The historical vocabulary and aligned pairs are already included in v3; use the existing files to reproduce the experiment. They are based on José Rizal's Noli me tángere and El Filibusterismo and Charles E. Derbyshire's published English translations. To regenerate the vocabulary (optional, requires internet), run:

    python data/historical_spanish/build_lexicon.py

See data/historical_spanish/README.md for source edition IDs, provenance, hashes, and details. Rebuilding the lexicon is not necessary to run the notebooks.

## 4. Execute the notebooks

Before rerunning, make a backup of outputs/Final Translation/ if you wish to retain the archived results. Running the notebooks writes new results to that folder.

Start Jupyter from the project root:

    python -m notebook

Open and run **all cells** of each notebook in this order:

1. **notebook/preprocessing.ipynb** — processes the three scan images with grayscale conversion, illumination correction, contrast enhancement, deskewing, global/Otsu/adaptive thresholding, final binarization and edge detection.
2. **notebook/text_recognitionv3.ipynb** — uses Tesseract spa+eng with the historical word list, four full-page and two line-based OCR candidates. It records confidence and coverage and chooses a primary full-page candidate.
3. **notebook/translation.ipynb** — calibrates the pretrained Marian model on eight aligned literary passages, translates all OCR candidates, retains already-English segments as recognized, and saves the primary and alternative drafts.

Use the same kernel configuration and scan selection throughout. The shared final_settings.py defaults to all three pages. For a smaller run, set MANUSCRIPT_PAGES before launching Jupyter, e.g.:

Linux/macOS:

    export MANUSCRIPT_PAGES=735771,Scan_20250423
    python -m notebook

Windows PowerShell:

    $env:MANUSCRIPT_PAGES = "735771,Scan_20250423"
    python -m notebook

The accepted IDs are 735771, Scan_20250423, and Scan_20250426. Keep the setting identical for all three stages. A subset rerun may overwrite aggregate CSV summaries with only that subset; use a separate local copy if preserving the full experiment.

For the archived v3 settings, retain RUN_HTR=False and USE_REFERENCE=False. No ground-truth graph or page-level reference score is generated in the default final run. The optional MANUSCRIPT_MT_MODEL setting overrides the model checkpoint; leave it unset to reproduce the default model.

## 5. Locate the results

    outputs/Final Translation/
      735771/
        processed_images/
        recognition/
        translation/
          primary_english.txt
      Scan_20250423/
        processed_images/
        recognition/
        translation/
          primary_english.txt
      Scan_20250426/
        processed_images/
        recognition/
        translation/
          primary_english.txt
      historical_spanish_user_words.txt
      historical_calibration_trials.csv
      historical_calibration_examples.csv
      recognition_summary.csv
      translation_summary.csv

For each page, open translation/primary_english.txt for the selected draft, translation/translations.csv for alternatives, translation/segments.csv for segment evidence, and recognition/results.csv for OCR diagnostics. The saved visual archives for the added scans can be extracted into the corresponding page folder; rerunning preprocessing recreates all PNGs directly. The earlier v2 results remain in outputsv2 (Preliminary Experimental Results)/ and are not the final v3 output directory.

The selected OCR confidence values (89.20, 91.96, and 67.93) are diagnostics rather than measured recognition accuracy. The historical BLEU and chrF++ scores are calibration metrics on eight literary passages, not translations of the archival pages. Human review of names, damaged words, dates, and historical meaning is required, particularly for Scan_20250426.

## 6. Compile the research manuscript

The manuscript uses the official ACM acmart class, sigconf proceedings layout, nonacm mode for an unpublished course paper. Install a current TeX distribution (TeX Live Full, MacTeX, or MiKTeX with acmart and its dependencies, including fonts and ACM-Reference-Format.bst). Alternatively, use Overleaf by uploading the source ZIP contents.

Place Main_Paper_Revised.tex and references.bib in the v3 project root, or extract Final_Manuscript_Source.zip into a standalone directory. The bundle preserves the real figure paths relative to its root. Do not rename the data/ or outputs/Final Translation/ directories.

Compile from that directory:

    latexmk -pdf Main_Paper_Revised.tex

If latexmk is unavailable:

    pdflatex Main_Paper_Revised.tex
    bibtex Main_Paper_Revised
    pdflatex Main_Paper_Revised.tex
    pdflatex Main_Paper_Revised.tex

The compiled file will be Main_Paper_Revised.pdf. The delivered Main_Paper_Final.pdf is the precompiled final paper. All figures reference the original or processed v3 PNGs, including the exact space in the Final Translation folder name. The source ZIP contains only the figures needed to typeset the manuscript, related source files, and this README; use your existing v3 project for running the experimental notebooks.
