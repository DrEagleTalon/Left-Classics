"""One-time ingest for the Preamble of the Industrial Workers of the World (IWW).

The Preamble was written in English, so the original column is the English and there is no
historical-translation column. Two versions are kept:

    I      the Preamble as amended at the fourth convention (1908): the base text
    V1905  the original Preamble adopted at the founding convention (Chicago, 1905)

Both come from Vincent St. John, The I.W.W.: Its History, Structure and Methods (1917), chapters (4)
and (2), as reprinted in the IWW's static archive (github.com/iww/archive.iww.org). Only the
Preamble itself (the blockquote on each page) is taken; St. John's narration around it is left out.
Paragraph 0 of each section is St. John's chapter title without its number.

Run once; after the lock file exists the YAML in text/ is the source of truth.
"""
import re
import sys
from pathlib import Path

from bs4 import BeautifulSoup

WORK = Path(__file__).resolve().parents[1]
REPO = WORK.parents[1]
sys.path.insert(0, str(REPO / "scripts" / "lib"))
from versify import P, attach_apparatus, build_section, dump, finalise  # noqa: E402

RAW = WORK / "sources" / "raw" / "en"
SRC = ("Vincent St. John, The I.W.W.: Its History, Structure and Methods (Chicago 1917), public domain; "
       "page {n} of the reprint in the IWW's static archive (archive.iww.org, about/official/StJohn/{n}/)")

# No repairs: the readings that differ from other printings are listed in cruxes.md, not changed.
CORRECTIONS = []

VERSIONS = [
    # sid, file, chapter, heading, date, title_en, output file
    ("I", "StJohn_4_index.html", 4, "I.W.W. Preamble", "1908",
     "The Preamble as amended in 1908", "01-preamble-1908.yaml"),
    ("V1905", "StJohn_2_index.html", 2, "The Original I. W. W. Preamble", "1905",
     "The original Preamble of 1905", "02-preamble-1905.yaml"),
]


def preamble(path):
    soup = BeautifulSoup(path.read_text(encoding="utf-8"), "html.parser")
    title = soup.find(id="page-title").get_text(" ", strip=True)
    quotes = soup.find(id="content").find_all("blockquote")
    assert len(quotes) == 1, f"{path.name}: expected one blockquote, found {len(quotes)}"
    paras = []
    for p in quotes[0].find_all("p"):
        t = re.sub(r"\s+", " ", p.get_text(" ").replace("\xa0", " ")).strip()
        t = re.sub(r"\s+([,.;:!?)])", r"\1", t)
        for old, new in CORRECTIONS:
            t = t.replace(old, new)
        if t:
            paras.append(t)
    return title, paras


def main():
    total = 0
    for sid, fname, n, heading, date, title_en, out in VERSIONS:
        title, paras = preamble(RAW / fname)
        assert title == f"({n}) {heading}", title
        A = [P("heading", heading)] + [P("p", t) for t in paras]
        vs, _ = build_section(sid, sid, "de", A, [], lang_a="en", single=True)
        attach_apparatus(vs, {}, "", {})
        vs = finalise(vs)
        meta = {"section": sid, "title_original": heading, "title_en": title_en,
                "author": "Industrial Workers of the World", "date": date,
                "original_language": "en", "anchor_language": "en",
                "source_original": SRC.format(n=n), "source_en": "None needed: the original is in English"}
        dump(WORK / "text" / out, meta, vs)
        print(sid, len(paras), "paragraphs,", len(vs), "verses")
        total += len(vs)
    print("IWW", total, "verses")


if __name__ == "__main__":
    main()
