# Raw Sources (Local Verification Only)

Full copies of third-party essays and PDFs are gitignored so this MIT-licensed repository never redistributes copyrighted full texts.

## Verifying Quotes Locally

To run `_tools/quotes.py` locally against Felix Rieseberg's essay:

1. Read or save the original essay from `https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/`.
2. Save a clean UTF-8 text transcription with standalone `Page 1` through `Page 10` lines at:
   `sources/raw/rieseberg-2026-how-to-be-more-ambitious.txt`
3. Run from the repository root:
   `python3 -I _tools/quotes.py --show-cuts`

Because `sources/raw/*.txt` is gitignored, your local verification file stays untracked.
