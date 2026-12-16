# Historical Philippine Spanish vocabulary and translation calibration

The source texts are independent of the three manuscript test scans. They were chosen because José Rizal wrote in Spanish in the Philippines near the target 1900–1901 period. These are literary rather than military correspondence sources, so they provide useful historical vocabulary but are not a substitute for a matched archival corpus.

| Work | Original publication | Digital edition |
|---|---|---|
| *Noli me tángere*, José Rizal | 1887 (annotated Spanish edition published in 1901) | [Project Gutenberg #47584](https://www.gutenberg.org/ebooks/47584) |
| *El Filibusterismo*, José Rizal | 1891 | [Project Gutenberg #30903](https://www.gutenberg.org/ebooks/30903) |
| *The Social Cancer*, translated by Charles E. Derbyshire | Early 20th century English translation | [Project Gutenberg #6737](https://www.gutenberg.org/ebooks/6737) |
| *The Reign of Greed*, translated by Charles E. Derbyshire | Early 20th century English translation | [Project Gutenberg #10676](https://www.gutenberg.org/ebooks/10676) |

Project Gutenberg identifies these historic works as public domain in the United States. The Spanish text files were downloaded on 2026-12-16. The original texts may contain historical spelling, editor's notes and proper names. The source transcriptions are not claimed to be diplomatic transcriptions of first editions.

- `period_word_frequencies.tsv`: 7,861 distinct word forms occurring at least three times (and at least two letters long) in 244,306 alphabetic tokens from the two Spanish ebook bodies. Unicode NFC, lowercased, no modern spelling normalization. Gutenberg header and footer excluded; edition notes and front matter within the body are included. Stage 2 exports these forms to a Tesseract `--user-words` file as lexical hints, not ground truth.
- `translation_calibration.csv`: eight manually aligned chapter-I passages from the Spanish books and their independent published English translations. Some English renderings are literary adaptations and not word-for-word matches. Used solely to select a Marian inference configuration (sentence vs. passage, optional glossary, beam width); NOT a held-out evaluation of the test manuscripts. The translated excerpts are not used as training data.
- `build_lexicon.py`: reproducible vocabulary generation. Run `python data/historical_spanish/build_lexicon.py` from the root (internet required only to regenerate it). An existing downloaded corpus can be supplied with `--local-dir`.

Original downloaded text SHA-256 (before normalization):

- #47584: `a1e437097e5c6b86baa0db08c3d091b76d46f347db5f1e1dd14bdfb1d3f84f8e` (140,405 tokens)
- #30903: `db839580d54d4f07cf03f45f51a3caaacb511aa08de7fd378aa0430bac852e77` (103,901 tokens)
