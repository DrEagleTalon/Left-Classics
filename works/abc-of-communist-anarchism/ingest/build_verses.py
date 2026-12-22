"""One-time ingest for Now and After: The ABC of Communist Anarchism (ABC).

English  Alexander Berkman, Now and After: The ABC of Communist Anarchism (New York: Vanguard Press, 1929),
         also issued as What Is Communist Anarchism?. Base text: the Muse source of The Anarchist Library
         (theanarchistlibrary.org/library/alexander-berkman-what-is-communist-anarchism), taken in 2009 from
         the Anarchy Archives transcription (dwardmac.pitzer.edu). Collation copy: the Marxists Internet
         Archive pages (reference/archive/berkman/1929/what-is-communist-anarchism/), transcribed by Andy
         Carloff for RevoltLib in 2021. The collation copy is read by collate() below, which prints every
         place where the two disagree in wording; it never changes the text. Repairs go through CORRECTIONS.

Written in English, so there is no translation column (as in VPP, AOE and MA).

Sections:
  P1929     Berkman's foreword, signed "Paris, 1928."
  INT       his introduction ("I want to tell you about Anarchism.")
  C1 to C31 the 31 chapters. Paragraph 0 is the chapter heading as the base text gives it.
Footnotes: the base text numbers its 24 notes through the book; here each sits in its chapter as
<chapter>.N<k>, numbered in order within the chapter (C6.N1 is the book's note 1).

Normalised: italics and bold (<em>, <strong>) are dropped and <sup> is flattened ("4th"); curly quotes become
straight quotes and the long dash becomes "--", as in the other English texts of the library. Numbered lists
(Muse " 1." items) get their numbers back in order, "1." "2." and so on. The one table (C27, strikes won and
lost in England, 1920 to 1927) is one paragraph with one verse per row, the cells divided by " | ". The
couplet Berkman quotes in C12 ("All the wheels stand still / When your strong arms so will") is set as two
paragraphs in both transcriptions; here it is one verse, its lines divided by " / ".

Run once. After the lock file exists the YAML in text/ is the source of truth.
"""
import difflib
import html
import json
import re
import sys
from pathlib import Path

WORK = Path(__file__).resolve().parents[1]
REPO = WORK.parents[1]
sys.path.insert(0, str(REPO / "scripts" / "lib"))
import segment  # noqa: E402
import versify  # noqa: E402
from versify import P, attach_apparatus, build_section, dump, finalise  # noqa: E402

RAW = WORK / "sources" / "raw" / "en" / "tal_alexander-berkman-what-is-communist-anarchism.muse"
COLL = WORK / "sources" / "raw" / "collation"
CLEAN = WORK / "sources" / "clean"

SRC = ("Alexander Berkman, Now and After: The ABC of Communist Anarchism (New York: Vanguard Press, 1929), "
       "public domain in the US; The Anarchist Library transcription (from the Anarchy Archives)")
TITLE = "Now and After: The ABC of Communist Anarchism"

# Obvious errors in the base transcription, listed in SOURCES.md. Applied to the raw text; each must occur once.
CORRECTIONS = [
    # C10: misspelling; the collation copy reads "occurrence".
    ("every-day occurence?", "every-day occurrence?"),
    # C26: misspelling; the collation copy reads "forswear".
    ("to foreswear compulsion", "to forswear compulsion"),
]

# Local to this ingest; the shared rules in scripts/lib are not changed.
# Places where the shared rules split inside one sentence: rejoin after these.
EN_NOBREAKS = [
    "1917, by Leon Trotsky.",             # C17.N1: a citation, title and place of publication
]
# Sentence ends the shared rules cannot see (a capital "I." reads as an initial): split between the halves.
EN_BREAKS = [
    ("just as you and I.", "And no man"),  # C13.34
]
NOBREAKS_USED, BREAKS_USED, USED = set(), set(), set()


def _split(text, lang):
    if "\n" in text:                                   # the table: one verse per row
        return text.split("\n")
    out = segment.split_sentences(text, lang)
    merged = []
    for s in out:
        hit = [nb for nb in EN_NOBREAKS if merged and merged[-1].endswith(nb)]
        if hit:
            NOBREAKS_USED.update(hit)
            merged[-1] = merged[-1] + " " + s
        else:
            merged.append(s)
    out = merged
    for a, b in EN_BREAKS:
        res = []
        for s in out:
            k = s.find(a + " " + b)
            if k >= 0:
                BREAKS_USED.add((a, b))
                res += [s[:k + len(a)].strip(), s[k + len(a):].strip()]
            else:
                res.append(s)
        out = res
    return out


def _para_sentences(text, lang, kind):
    if kind in ("heading", "signature"):
        return [text]
    return _split(text, lang)


versify.para_sentences = _para_sentences


# ---------------------------------------------------------------- reading the Muse text

def inline(s):
    s = re.sub(r"</?(?:em|strong|sup)>", "", s)
    for a, b in (("‘", "'"), ("’", "'"), ("“", '"'), ("”", '"'), ("—", "--"), ("–", "-"), ("\xa0", " ")):
        s = s.replace(a, b)
    s = re.sub(r"[ \t]+", " ", s).strip()
    return s


def load():
    t = RAW.read_text(encoding="utf-8")
    for a, b in CORRECTIONS:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
        USED.add(a)
    lines = [ln for ln in t.split("\n") if not ln.startswith("#")]
    k = next(i for i, ln in enumerate(lines) if ln.startswith("[1] "))
    return lines[:k], lines[k:]


def blocks(lines):
    out, cur = [], []
    for ln in lines + [""]:
        if ln.strip():
            cur.append(ln)
        elif cur:
            out.append(cur)
            cur = []
    return out


def parse():
    body, notes_raw = load()
    notes = {}
    for b in blocks(notes_raw):
        m = re.match(r"^\[(\d+)\] (.*)$", " ".join(b))
        assert m, b
        notes[int(m.group(1))] = inline(m.group(2))
    assert sorted(notes) == list(range(1, len(notes) + 1)), sorted(notes)
    secs, cur, items = {}, None, 0
    quote = False
    for b in blocks(body):
        first = b[0]
        m = re.match(r"^\*\*\*? (.*)$", first)
        if m:
            head = m.group(1).strip()
            if head == "Foreword":
                sid = "P1929"
            elif head == "Introduction":
                sid = "INT"
            else:
                mc = re.match(r"^Chapter (\d+): ", head)
                sid = f"C{mc.group(1)}"
            assert len(b) == 1 and sid not in secs, b
            cur = secs[sid] = {"heading": inline(head), "body": [], "notes": {}}
            items = 0
            continue
        if first == "<quote>":
            quote = True
            continue
        if first == "</quote>":
            quote = False
            continue
        if quote:
            assert " ".join(b) == "Paris, 1928.", b
            cur["body"].append(P("signature", inline(" ".join(b))))
            continue
        if first.startswith(" Year "):                  # the table in C27
            rows = [re.split(r"\s*\|\|?\s*", ln.strip()) for ln in b]
            assert all(len(r) == 3 for r in rows), rows
            cur["body"].append(P("p", "\n".join(" | ".join(r) for r in rows)))
            items = 0
            continue
        text = " ".join(x.strip() for x in b)
        if cur["body"] and cur["body"][-1]["text"] == "'All the wheels stand still":
            cur["body"][-1]["text"] += " / " + inline(text)   # C12: the two lines of the couplet are one verse
            USED.add("couplet")
            continue
        mi = re.match(r"^1\. (.*)$", text) if first.startswith(" 1. ") else None
        if mi:
            items += 1
            text = f"{items}. {mi.group(1)}"
        else:
            items = 0
        text = inline(text)
        text = re.sub(r"\[(\d+)\]", lambda m: f" [[N{m.group(1)}]]", text)
        cur["body"].append(P("p", text))
    # footnotes: renumber within each chapter
    seen = []
    for sid, s in secs.items():
        k = 0
        for p in s["body"]:
            def ref(m):
                nonlocal k
                k += 1
                n = int(m.group(1))
                seen.append(n)
                s["notes"][k] = [P("note", notes[n])]
                s.setdefault("book_note", {})[k] = n
                return f" [[F{k}]]"
            p["text"] = re.sub(r"\s*\[\[N(\d+)\]\]", ref, p["text"])
    assert seen == list(range(1, len(notes) + 1)), seen
    assert list(secs) == ["P1929", "INT"] + [f"C{i}" for i in range(1, 32)], list(secs)
    return secs


# ---------------------------------------------------------------- the collation copy

def mia_words():
    """Word list of each section of the Marxists Internet Archive copy, notes left out."""
    out = {}
    names = {"P1929": "forward.html", "INT": "introduction.html"}
    names.update({f"C{i}": f"chapter-{i}.html" for i in range(1, 32)})
    for sid, name in names.items():
        t = (COLL / name).read_text(encoding="utf-8", errors="replace")
        t = t.split('<p class="skip">', 1)[1]
        t = re.split(r"<h3>\s*Footnotes|<hr class=\"end\">", t)[0]
        t = html.unescape(re.sub(r"<[^>]+>", " ", t))
        out[sid] = words(t)
    return out


def words(s):
    s = re.sub(r"[‘’'“”\"]", "", s)
    return re.findall(r"[A-Za-z0-9öéèâäüçñïôæë]+", s)


def collate(secs):
    """Print the places where the base text and the collation copy differ in wording."""
    mia = mia_words()
    n = 0
    for sid, s in secs.items():
        base = words(re.sub(r"\[\[[A-Z]\d+\]\]", "", " ".join(p["text"] for p in s["body"])))
        sm = difflib.SequenceMatcher(None, base, mia[sid], autojunk=False)
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag != "equal":
                n += 1
                ctx = " ".join(base[max(0, i1 - 4):i1])
                print(f"  {sid:5} {tag:7} base[{' '.join(base[i1:i2])}] mia[{' '.join(mia[sid][j1:j2])}]  after: {ctx}")
    print(n, "differences")


# ---------------------------------------------------------------- writing

# Paragraphs of the base text that the collation copy does not have (it seems to have lost a page or more at
# the end of C18). They are flagged for checking against the 1929 printing.
NOT_IN_COLLATION = {"C18": [30, 31] + list(range(33, 41))}
FLAGGED = set()


def flag(sid, vs):
    for v in vs:
        pn = int(v["id"].split(".")[-2])
        if "N" not in v["id"].split(".")[1] and pn in NOT_IN_COLLATION.get(sid, []):
            v["review"] = True
            v["review_reason"] = ("This paragraph is not in the collation copy (Marxists Internet Archive), which seems to "
                                  "have lost text at the end of the chapter; check it against the 1929 printing")
            FLAGGED.add((sid, pn))


def meta(sid, title):
    return {"section": sid, "title_original": title, "title_en": title, "author": "Alexander Berkman",
            "date": "1929", "original_language": "en", "anchor_language": "en", "source_original": SRC,
            "source_en": "None needed: the original is in English"}


def number(sid, paras, para0_heading=True):
    vs, _ = build_section(sid, sid, "de", paras, [], lang_a="en", single=True, para0_heading=para0_heading)
    attach_apparatus(vs, {}, f"{sid}.", {})
    return vs


def slug(t):
    return re.sub(r"[^a-z0-9]+", "-", t.lower()).strip("-")


def main():
    secs = parse()
    if "--collate" in sys.argv:
        collate(secs)
        return
    clean, total = {}, 0
    for sid, s in secs.items():
        vb = number(sid, [P("heading", s["heading"])] + s["body"])
        flag(sid, vb)
        vn = []
        for k, paras in s["notes"].items():
            vn += number(f"{sid}.N{k}", paras, para0_heading=False)
        vs = finalise(vb + vn)
        name = {"P1929": "00-front/1-foreword", "INT": "00-front/2-introduction"}.get(sid)
        if not name:
            name = f"01-chapters/{int(sid[1:]):02d}-{slug(s['heading'].split(': ', 1)[1])}"
        dump(WORK / "text" / f"{name}.yaml", meta(sid, s["heading"]), vs)
        total += len(vs)
        clean[sid] = {"heading": s["heading"], "body": [p["text"] for p in s["body"]],
                      "notes": {str(k): [p["text"] for p in ps] for k, ps in s["notes"].items()},
                      "book_notes": s.get("book_note", {})}
        print(f"{sid:6} {len(s['body']):4} paragraphs {len(vb):5} verses   notes {len(s['notes'])} {len(vn):3} verses")
    assert USED == {a for a, _ in CORRECTIONS} | {"couplet"}
    assert FLAGGED == {(k, n) for k, ns in NOT_IN_COLLATION.items() for n in ns}, FLAGGED
    assert NOBREAKS_USED == set(EN_NOBREAKS), set(EN_NOBREAKS) - NOBREAKS_USED
    assert BREAKS_USED == set(EN_BREAKS), set(EN_BREAKS) - BREAKS_USED
    print("total", total)
    CLEAN.mkdir(parents=True, exist_ok=True)
    (CLEAN / "en.json").write_text(json.dumps(clean, ensure_ascii=False, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
