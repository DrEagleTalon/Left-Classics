# Sources: Now and After: The ABC of Communist Anarchism (ABC)

## Original column

**Text.** Alexander Berkman, *Now and After: The ABC of Communist Anarchism*, New York: Vanguard Press, 1929, also issued under the title *What Is Communist Anarchism?*. Berkman wrote it in France and dated the foreword "Paris, 1928." He wrote in English, so there is no translation column, as in VPP, AOE and MA.

**Base text.** The Muse source of The Anarchist Library (`theanarchistlibrary.org/library/alexander-berkman-what-is-communist-anarchism`, fetched as `.muse`), which says it was taken on 12 March 2009 from the Anarchy Archives transcription (dwardmac.pitzer.edu) of the 1929 Vanguard edition. It is complete and clean: foreword, introduction, 31 chapters and 24 numbered notes.

**Collation copy.** The Marxists Internet Archive pages (`marxists.org/reference/archive/berkman/1929/what-is-communist-anarchism/`, one page per chapter), transcribed by Andy Carloff for RevoltLib in 2021. They read like uncorrected scanning of a printed copy: "modem" for "modern", "ant" for "and", "Boilers" for "toilers", lines repeated or moved at page breaks. They are used only to check the base text. `python works/abc-of-communist-anarchism/ingest/build_verses.py --collate` prints every place where the two copies differ in wording; it changes nothing.

**Rights.** Berkman died in 1936. The book was first published in the United States in 1929, and works published there in 1929 entered the public domain on 1 January 2025. Outside the US the term is life plus 70 years or less in most countries, so it is free there too. Not used: the introduction to the 1972 Dover reprint and the later Freedom Press abridgement (*ABC of Anarchism*), which are later editions with matter of their own.

## Sections and numbering

| Section | Contents |
|---|---|
| `P1929` | Berkman's foreword, signed "Paris, 1928." (`P1929.14.1`, kind `signature`) |
| `INT` | his introduction ("I want to tell you about Anarchism.") |
| `C1` to `C31` | the 31 chapters. Paragraph 0 is the heading as the base text gives it, for example `C20.0.1` "Chapter 20: What is Anarchism?" |

Neither transcription shows any grouping of the chapters into parts. Later printings speak of a Part One ("Now"); if the 1929 printing has part titles, they can go in as headings without renumbering (see cruxes.md).

**Footnotes.** The base text numbers its 24 notes through the book. Each sits in its chapter as `<chapter>.N<k>`, numbered in order within the chapter: the book's note 1 is `C6.N1`, its note 24 is `C31.N1`. The verse with the marker lists the note under `footnotes`. The collation copy prints the notes as asterisks at the end of each chapter, or in one case (`C14.N2`) inside the paragraph.

**Normalised in the ingest.** Italics and bold are dropped, as emphasis is dropped elsewhere in the library. Curly quotes become straight quotes and the long dash becomes "--", as in MA and AOE; a short dash in dates ("1789-1793") becomes a hyphen. "4<sup>th</sup>" becomes "4th". The Muse lists (13 items in `C1`, `C5`, `C8` and `C25`) get their numbers back, "1." "2." and so on; how the 1929 printing set them is not known. The table of strikes in `C27` is one paragraph, one verse per row, cells divided by " | " (`C27.41.1` to `C27.41.9`). The two lines Berkman quotes in `C12` ("All the wheels stand still / When your strong arms so will") are one verse, `C12.29.1`; both transcriptions set them as two paragraphs. Spelling is kept as in the base text, including "coöperation", "régime", "rôle", "aëroplanes", "reëstablished", "to-day" and "Bolsheviki".

## Repairs

Listed in `CORRECTIONS` in `ingest/build_verses.py`. Each follows the collation copy. Neither could be checked against a scan.

- `C10.57.2`: "every-day occurence" corrected to "occurrence".
- `C26.28.2`: "to foreswear compulsion" corrected to "forswear".

**Kept as printed.** Both copies agree on these, so they are left and listed in cruxes.md: the missing full stop after "Let us look into it" (`C4.15.5`); the missing opening quote at `C27.21.1`; the mismatched quotes at `C27.66.1`. The base text sets dialogue in single quotes up to `C13` and in double quotes from `C14`; that is kept.

## The two transcriptions compared

The collation script reports 325 places where the word sequences differ. Read through, nearly all are scanning errors in the collation copy, its placing of notes and list numbers, or words it joins or splits ("coldblooded", "some one"). What is left:

- **Spelling.** The base text has "Tsar", "Tsarist", "Tsardom" (43 verses), "coöperation" (46 verses), "régime" (19 verses), "employees", "realises", "favour", "amongst", "instil", "axe", "blacklegs" and "buncombe". The collation copy has "Czar", "cooperation", "regime", "employes", "realizes", "favor", "among", "instill", "ax", "black legs" and "bunkum" in the same places. The collation copy looks like a scan of a printed copy, so its forms may be the 1929 printing's; the base text may have been regularised by its transcriber. Only a scan can settle it. The original column keeps the base text; a modern draft spells in today's way anyway.
- **Wording.** A few readings differ in a way scanning does not explain. They are listed in cruxes.md.
- **Missing text.** The collation copy does not have paragraphs 30, 31 and 33 to 40 of `C18`. It seems to have lost text at the end of that chapter. These 28 verses carry `review: true` until someone checks them against the 1929 printing. Going the other way, the collation copy repeats a passage in `C8` and in `C12` at what look like page breaks; that is its own error.

## Sentence splitting

The shared splitter in `scripts/lib/segment.py` is used with two local additions in the ingest. `scripts/lib` is unchanged.

- The note citing Trotsky's *1917* ("1917, by Leon Trotsky. Moscow, 1925.") stays in one verse, `C17.N1.1.1`.
- "just as you and I. And no man turns scoundrel" is split after "I." (`C13.34.5` and `C13.34.6`); the shared rules read a capital "I." as an initial.

Berkman writes in short sentences and dialogue, so many verses are a few words long ("Why?", "Let us see."). Quoted speech that runs over two sentences is split at the sentence end inside the quote, as elsewhere in the library ("It might be possible," you say, "if we could do without government. / But can we?", `C21.1.1` and `C21.1.2`). Initials ("I. W. W.", "N. Y.", "John P. Altgeld", "G.P.U.") stay inside their verses.

## Alignment

There is only one text column, so nothing is aligned. **28 review flags**, all in `C18`, for the paragraphs the collation copy lacks (see above). Checks made before the lock: every section has as many paragraphs as the base text; every footnote marker has its note and every note its marker, in order 1 to 24; no verse is empty or punctuation only; no Muse markup, curly quotes or long dashes are left. Verses that start in lower case, end without punctuation or end in an abbreviation were all read; the two split repairs above came from that. Twenty verses across the foreword, the introduction and chapters 1 to 31 were read against the source.

## Verse counts

| Section | Title | Paragraphs (without heading) | Notes | Verses |
|---|---|---|---|---|
| `P1929` | Foreword | 14 | 0 | 39 |
| `INT` | Introduction | 25 | 0 | 42 |
| `C1` | What Do You Want Out Of Life? | 46 | 0 | 108 |
| `C2` | The Wage System | 36 | 0 | 89 |
| `C3` | Law and Government | 68 | 0 | 174 |
| `C4` | How the System Works | 47 | 0 | 149 |
| `C5` | Unemployment | 33 | 0 | 97 |
| `C6` | War? | 58 | 1 | 190 |
| `C7` | Church and School | 18 | 0 | 44 |
| `C8` | Justice | 116 | 0 | 349 |
| `C9` | Can The Church Help You? | 42 | 0 | 106 |
| `C10` | Reformer and Politician | 60 | 0 | 236 |
| `C11` | The Trade Union | 50 | 0 | 208 |
| `C12` | Whose Is The Power? | 40 | 0 | 121 |
| `C13` | Socialism | 70 | 1 | 278 |
| `C14` | The February Revolution | 28 | 2 | 108 |
| `C15` | Between February and October | 31 | 0 | 128 |
| `C16` | The Bolsheviki | 39 | 6 | 176 |
| `C17` | Revolution and Dictatorship | 29 | 1 | 81 |
| `C18` | The Dictatorship at Work | 40 | 2 | 161 |
| `C19` | Is Anarchism Violence? | 56 | 2 | 151 |
| `C20` | What is Anarchism? | 33 | 0 | 72 |
| `C21` | Is Anarchy Possible? | 38 | 0 | 150 |
| `C22` | Will Communist Anarchism Work? | 67 | 1 | 279 |
| `C23` | Non-Communist Anarchists | 12 | 1 | 39 |
| `C24` | Why Revolution? | 23 | 1 | 93 |
| `C25` | The Idea is the Thing | 40 | 0 | 124 |
| `C26` | Preparation | 74 | 0 | 260 |
| `C27` | Organization of Labor for the Social Revolution | 80 | 1 | 307 |
| `C28` | Principles and Practice | 20 | 0 | 78 |
| `C29` | Consumption and Exchange | 43 | 2 | 161 |
| `C30` | Production | 34 | 2 | 152 |
| `C31` | Defense of the Revolution | 31 | 1 | 133 |
| total | | 1441 | 24 | 4883 |

## Raw file checksums (SHA-256)

From `sources/MANIFEST.yaml`. The first file is the base text; the rest are the collation copy.

```
d100ec15e8fe959d4a7aa5f727b216e7898774e9062f27aee7c880ee7c1f773e  sources/raw/en/tal_alexander-berkman-what-is-communist-anarchism.muse
daf8ff08ef696efe9f58cdf2bc45a8c21375a1fbab146c70699cbe0eeeb43b9b  sources/raw/collation/forward.html
44d61c6eef00903cf2b3d323388ad8b156e570c0e97ed542fc44608f27e0c305  sources/raw/collation/introduction.html
1748e821e8d3ff2399ecb95c587f8c1260b64a7d087f3a3d811ea1275226387d  sources/raw/collation/chapter-1.html
2a92fd8dd4b9e4146e1cd3faed42c4d4f16de37b995f1498b82076c859e94836  sources/raw/collation/chapter-2.html
13d32f5af33b85305bbe360f5015396c4993be56e4dba24e8cef5bbb2d087793  sources/raw/collation/chapter-3.html
1fbbb276ac073f87dee104ea5f3d1a8824fc6d8644a383b2f00f22a9d12776f6  sources/raw/collation/chapter-4.html
5d6b39ab7fa5b81a1e3612445f69c7d9ca5d33d422bf00f78ff0637077dd0426  sources/raw/collation/chapter-5.html
6759f9808e96a586d9f017b93d2ad79210c25f24d3cb6431302b2ea5de1d0905  sources/raw/collation/chapter-6.html
3b06adea275ebd65d642a06f2c2436ace3852a8075e2e30e3630ac7a18bbe5d3  sources/raw/collation/chapter-7.html
3241eff20a46293b872428fc4e9b9da97b142c65fda226149205d0b1e5daa1be  sources/raw/collation/chapter-8.html
8ea24d3ccc8171d1459c70b6f59ea3f361b3e8cd1859a9d3a9660f5c5beaa16a  sources/raw/collation/chapter-9.html
e40a40ff3ae1aac769f635057dce3c5ad5289348e6d2d0d43748ffaf1800a5b9  sources/raw/collation/chapter-10.html
6a3e8a9e97f38e9b754638937a86dbc77790b47474615dc4b118e5cca9409612  sources/raw/collation/chapter-11.html
cf8c7c0ce64389c1fc030c205b1c6d06cc9b4a50c229afaa4a7d3d746909963d  sources/raw/collation/chapter-12.html
8c095a0f4f7518a9eda33e27ccfd86c010610b0ba68469bae1ec57fb3b7db1a4  sources/raw/collation/chapter-13.html
a445f0c8f197f1a19cd952a300d329a175e91555ce5b231f7514ea93fd272b8d  sources/raw/collation/chapter-14.html
eda46ede0fa2008eefd5778cf3bba6a43d708ad07a4e893f8f91e00627c90682  sources/raw/collation/chapter-15.html
0d715984c14ddc75014d33103ed10b0a29cdd931933a9c7327f587e7804cc3ca  sources/raw/collation/chapter-16.html
cfa16adf819eed33dcca99f9403ef7fe31b56acad5ec90ade108adddf0aa0e72  sources/raw/collation/chapter-17.html
51c65b045509e52c4400f3a4f26379d5b5c06cf913f7db1558149f2d47ced7c5  sources/raw/collation/chapter-18.html
348670802a81f913aded2e320ec449d4ab885baaf25a703a5130041dc9fd7ccc  sources/raw/collation/chapter-19.html
ad46f900723fbfdb7551dc74338e24f1b1f58a8cdaed7dcc8ae4b52c3983f4c1  sources/raw/collation/chapter-20.html
ea105cd59b4d6039d86a222bb7da8da994efce84fcf67448cb92af39c850a94f  sources/raw/collation/chapter-21.html
70dfe533c46906aef6ac2e2daea2b765a64dc8ff415e9cc0e557143683975b4d  sources/raw/collation/chapter-22.html
247a7b3f35986033527a0d23345aa06d3a701a3bd3422671fba892f7a51cfb1a  sources/raw/collation/chapter-23.html
1ad8a99e6353685bb34cd0fa8c59dba76a970f1b5c33eb90a6acfcfd02dc107b  sources/raw/collation/chapter-24.html
617d9fffef8817ce39c185c27c7c511f126a69dacd8b18465a2354fe2c717878  sources/raw/collation/chapter-25.html
e4900353adda983d04cdaecdb158b38e0494539fb1ab364458e91a343c68150a  sources/raw/collation/chapter-26.html
380bdcb92f35d158f5a2e218ddcd9c67e58fbeccad705a94d624a4146146d188  sources/raw/collation/chapter-27.html
de94aa2bf0d33333d57fd923e7ab22cfeb0e19ad9acf5155f21d66b994bb09f0  sources/raw/collation/chapter-28.html
0b8069c6ce3f0dc3b7769baaac72ea9c9c4d0093d300e1a3f3dc25449e793459  sources/raw/collation/chapter-29.html
0298896ecb7c9aa45493aa739968febad6730af9de0f23caf2a02b245d6d6412  sources/raw/collation/chapter-30.html
c24485f8f97b65d48ecbc0cd432e09ac788f37c3fe24997961ba72cc280d95bb  sources/raw/collation/chapter-31.html
```
