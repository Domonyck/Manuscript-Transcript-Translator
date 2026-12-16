"""Build a period vocabulary from two independent Spanish public-domain texts."""
import argparse
import csv
import hashlib
import re
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.request import urlopen

SOURCES = {47584: "https://www.gutenberg.org/cache/epub/47584/pg47584.txt",
           30903: "https://www.gutenberg.org/cache/epub/30903/pg30903.txt"}
WORDS = re.compile(r"[^\W\d_]+", re.UNICODE)
MIN_COUNT = 3


def words(text):
    return WORDS.findall(unicodedata.normalize("NFC", text).lower())


def build(local_dir=None):
    counts = Counter()
    for number, url in SOURCES.items():
        if local_dir:
            raw = (Path(local_dir) / f"pg{number}.txt").read_bytes()
        else:
            with urlopen(url, timeout=60) as response:
                raw = response.read()
        text = raw.decode("utf-8-sig")
        body = re.split(r"(?im)^\*\*\* START OF THE PROJECT GUTENBERG EBOOK[^\n]*\n", text, maxsplit=1)[1]
        body = re.split(r"(?im)^\*\*\* END OF THE PROJECT GUTENBERG EBOOK", body, maxsplit=1)[0]
        vocab = words(body)
        counts.update(vocab)
        print(f"Gutenberg #{number}: {len(vocab):,} tokens, SHA-256 {hashlib.sha256(raw).hexdigest()}")
    destination = Path(__file__).with_name("period_word_frequencies.tsv")
    with destination.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t", lineterminator="\n")
        writer.writerow(["word", "count"])
        writer.writerows(sorted((word, count) for word, count in counts.items()
                                if len(word) >= 2 and count >= MIN_COUNT))
    print(f"Total corpus tokens: {sum(counts.values()):,}; saved {destination}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--local-dir", type=Path, help="Directory containing pg47584.txt and pg30903.txt instead of downloading")
    build(parser.parse_args().local_dir)
