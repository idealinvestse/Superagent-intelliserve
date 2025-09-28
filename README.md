# PDF to Markdown Extractor

This project contains several Python scripts for extracting content from PDF files and converting them to Markdown format.

## Scripts

1. **extract_pdfs.py** - Original simple extractor using PyPDF2 (extracts first 5 pages only)
2. **advanced_pdf_extractor.py** - Enhanced extractor using multiple libraries (PyMuPDF, pdfplumber, PyPDF2)
3. **improved_pdf_extractor.py** - Further improved text formatting
4. **ocr_pdf_extractor.py** - OCR-based extractor for image-only PDFs

## Results

After running the extraction scripts, we found that the PDF files in this directory are image-based PDFs with no extractable text content. The extraction results show references to images on each page but no actual text content.

## Requirements

- PyPDF2
- PyMuPDF (fitz)
- pdfplumber
- pytesseract (for OCR)
- Pillow

## Installation

```bash
pip install PyPDF2 pymupdf pdfplumber pytesseract pillow
```

## Usage

```bash
python improved_pdf_extractor.py
```

## Note on OCR

To use OCR capabilities, you need to install Tesseract-OCR separately:
- Windows: https://github.com/UB-Mannheim/tesseract/wiki
- macOS: `brew install tesseract`
- Linux: `sudo apt install tesseract-ocr`

After installing Tesseract-OCR, you may need to adjust the path in the script based on your installation location.
