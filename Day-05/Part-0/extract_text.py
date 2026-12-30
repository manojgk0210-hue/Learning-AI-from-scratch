"""
Convert every PDF in by-topic/ to a plain .txt file in by-topic/text/
so the text can be read directly.

Run:  python extract_text.py
"""
from pathlib import Path

from pypdf import PdfReader

SOURCE_DIR = Path("by-topic")
OUTPUT_DIR = SOURCE_DIR / "text"

OUTPUT_DIR.mkdir(exist_ok=True)

for pdf_file in sorted(SOURCE_DIR.glob("*.pdf")):
    reader = PdfReader(pdf_file)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        pages.append(f"===== page {number} =====\n{page.extract_text() or ''}")
    text = "\n\n".join(pages)

    out_file = OUTPUT_DIR / (pdf_file.stem + ".txt")
    out_file.write_text(text, encoding="utf-8")
    print(f"{pdf_file.name}: {len(reader.pages)} pages -> {out_file}")

print("Done.")
