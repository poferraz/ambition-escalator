# sources - raw texts and source cards

One job: store immutable raw sources in `raw/` and one structured source card per source here.

## Inputs
- Working (new ingestion): raw text placed in `raw/`
- Reference (every run): `../_meta/schema.md`
- Reference (every run): `../_meta/sources.txt`
- Reference (every run): `../_meta/keep-out.txt`
- Reference (every run): `../_templates/source.md`

Do NOT load: `concepts/`, `plans/`, or other `sources/` cards unless cross-referencing a gap.

## Process
1. Copy the untouched or faithfully transcribed paged text into `raw/` (use standalone `Page N` lines for paged PDFs). Never edit `raw/` after ingest.
2. Declare a short citation key in `../_meta/sources.txt` if the filename is long.
3. Copy `../_templates/source.md` to `{slug}.md` and record citation format, OCR/transcription fixes, gaps, and keep-out notes (putting any sensitive terms in `../_meta/keep-out.txt`).
4. Populate the `## Parts` table once concept notes exist so every link resolves.
5. Rebuild the shelf index from the root: `python3 -I _tools/index.py sources`.

## Outputs
- `{slug}.md` -> `sources/`
- `_index.md` -> `sources/`

## Check
Run `python3 -I _tools/links.py` and `python3 -I _tools/release_check.py --strict-public` from the root (both must exit 0). When local raw files are present in `raw/` (see [raw/README.md](raw/README.md)), also run `python3 -I _tools/quotes.py --show-cuts`.
