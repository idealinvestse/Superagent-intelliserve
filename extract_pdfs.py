import pathlib
from PyPDF2 import PdfReader

PDF_FILES = ["dokumentation.pdf", "grok_report.pdf"]

for pdf_name in PDF_FILES:
    pdf_path = pathlib.Path(pdf_name)
    if not pdf_path.exists():
        print(f"[warn] {pdf_path} not found, skipping")
        continue

    try:
        reader = PdfReader(str(pdf_path))
        first_pages_text = []
        for page in reader.pages[:5]:
            txt = page.extract_text()
            if not txt:
                print(f"[debug] Page {reader.pages.index(page)} of {pdf_name} has no text extracted")
                txt = ""
            first_pages_text.append(txt)

        output_path = pdf_path.with_name(pdf_path.stem + "_excerpt.txt")
        output_path.write_text("\n\n".join(first_pages_text), encoding="utf-8")
        print(f"[info] Wrote excerpt to {output_path}")
    except Exception as e:
        print(f"[error] Failed processing {pdf_path}: {e}")
