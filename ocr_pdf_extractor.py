#!/usr/bin/env python3
"""
OCR-based PDF to Markdown Extractor

This script extracts content from PDF files using OCR when necessary and converts them to Markdown format.
"""

import os
import pathlib
from typing import List, Dict, Optional
import re
import io
import shutil
import platform
import argparse
from pathlib import Path

# Try to import different PDF processing libraries
try:
    import fitz  # PyMuPDF
    PymuPDF_AVAILABLE = True
except ImportError:
    PymuPDF_AVAILABLE = False
    print("PyMuPDF not available. Install with: pip install pymupdf")

try:
    import pdfplumber
    PDFPLUMBER_AVAILABLE = True
except ImportError:
    PDFPLUMBER_AVAILABLE = False
    print("pdfplumber not available. Install with: pip install pdfplumber")

try:
    from PyPDF2 import PdfReader
    PyPDF2_AVAILABLE = True
except ImportError:
    PyPDF2_AVAILABLE = False
    print("PyPDF2 not available. Install with: pip install PyPDF2")

# Try to import OCR libraries
try:
    import pytesseract
    from PIL import Image
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False
    print("OCR libraries not available. Install with: pip install pytesseract pillow")

# Optional: structured output for tesseract (TSV)
try:
    from pytesseract import Output as TesseractOutput
except Exception:
    TesseractOutput = None


class OCRPDFToMarkdownExtractor:
    """A class to extract PDF content using OCR when necessary and convert it to Markdown format."""
    
    def __init__(self):
        """Initialize the extractor with available libraries."""
        self.available_libraries = []
        if PymuPDF_AVAILABLE:
            self.available_libraries.append("pymupdf")
        if PDFPLUMBER_AVAILABLE:
            self.available_libraries.append("pdfplumber")
        if PyPDF2_AVAILABLE:
            self.available_libraries.append("pypdf2")
        
        if not self.available_libraries:
            raise Exception("No PDF processing libraries available. Please install at least one of: pymupdf, pdfplumber, PyPDF2")
        
        print(f"Available PDF processing libraries: {', '.join(self.available_libraries)}")
        
        # Output & formatting options
        self.save_images = True
        self.assets_root = pathlib.Path("assets")
        self.detect_code_blocks = True
        self.detect_bullets = True
        self.ocr_language = None  # Will auto-detect if None

        if OCR_AVAILABLE:
            # Resolve Tesseract-OCR executable automatically if possible
            self._resolve_tesseract_cmd()
            print("OCR capabilities available")
        else:
            print("OCR capabilities NOT available - will only extract text directly")

    def _resolve_tesseract_cmd(self) -> None:
        """Attempt to auto-detect tesseract executable across platforms."""
        # If already configured, respect it
        current = getattr(pytesseract.pytesseract, "tesseract_cmd", None)
        if current and os.path.isfile(current):
            print(f"Using configured Tesseract at: {current}")
            return

        # 1) Check env override
        env_vars = [
            "TESSERACT_CMD",
            "TESSERACT_PATH",
            "TESSERACT_EXE",
        ]
        for var in env_vars:
            val = os.environ.get(var)
            if val and os.path.isfile(val):
                pytesseract.pytesseract.tesseract_cmd = val
                print(f"Detected Tesseract from %{var}%: {val}")
                return

        # 2) Check PATH
        which = shutil.which("tesseract")
        if which and os.path.isfile(which):
            pytesseract.pytesseract.tesseract_cmd = which
            print(f"Detected Tesseract on PATH: {which}")
            return

        # 3) Common install locations (Windows)
        if platform.system().lower().startswith("win"):
            candidates = [
                r"C:\\Program Files\\Tesseract-OCR\\tesseract.exe",
                r"C:\\Program Files (x86)\\Tesseract-OCR\\tesseract.exe",
                # UB Mannheim installer typical path
                r"C:\\Users\\%USERNAME%\\AppData\\Local\\Programs\\Tesseract-OCR\\tesseract.exe",
            ]
            expanded = [os.path.expandvars(p) for p in candidates]
            for path in expanded:
                if os.path.isfile(path):
                    pytesseract.pytesseract.tesseract_cmd = path
                    print(f"Detected Tesseract in common location: {path}")
                    return

        # 4) macOS/Linux common paths (best effort)
        unix_candidates = [
            "/usr/bin/tesseract",
            "/usr/local/bin/tesseract",
            "/opt/homebrew/bin/tesseract",
            "/opt/local/bin/tesseract",
        ]
        for path in unix_candidates:
            if os.path.isfile(path):
                pytesseract.pytesseract.tesseract_cmd = path
                print(f"Detected Tesseract in common unix location: {path}")
                return

        # Not found; leave default and let runtime error guide installation
        print("Warning: Tesseract-OCR not found. Please install it and re-run. See README for instructions.")
    
    def extract_with_pymupdf_and_ocr(self, pdf_path: str) -> str:
        """Extract text using PyMuPDF with OCR fallback for image-based PDFs."""
        doc = fitz.open(pdf_path)
        md_content = []
        
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            
            # Add page separator with page number
            if page_num > 0:
                md_content.append(f"\n\n---\n\n# Page {page_num + 1}\n\n")
            else:
                md_content.append(f"# Page {page_num + 1}\n\n")
            
            # First try to extract text directly
            text = page.get_text("text")
            
            # If no text was extracted, try OCR
            if not text.strip() and OCR_AVAILABLE:
                print(f"Page {page_num + 1} has no extractable text, attempting OCR...")
                # Convert page to image
                mat = fitz.Matrix(2.0, 2.0)  # zoom factor
                pix = page.get_pixmap(matrix=mat)
                
                # Convert to PIL Image
                img_data = pix.tobytes("png")
                img = Image.open(io.BytesIO(img_data))
                
                # Optionally export page image and link
                if self.save_images:
                    assets_dir = self._ensure_assets_dir(pdf_path)
                    img_name = f"page-{page_num + 1}.png"
                    (assets_dir / img_name).write_bytes(img_data)
                    rel_path = self._relative_asset_path(assets_dir / img_name)
                    md_content.append(f"![Page {page_num + 1}]({rel_path})\n\n")
                
                # Perform OCR with language detection
                ocr_kwargs = {}
                if self.ocr_language:
                    ocr_kwargs['lang'] = self.ocr_language
                try:
                    text = pytesseract.image_to_string(img, **ocr_kwargs)
                    print(f"OCR extracted {len(text)} characters from page {page_num + 1}")
                except Exception as e:
                    # If language-specific OCR fails, try with default language
                    if self.ocr_language:
                        print(f"OCR with language '{self.ocr_language}' failed: {e}")
                        print("Falling back to default language detection")
                        text = pytesseract.image_to_string(img)
                        print(f"OCR extracted {len(text)} characters from page {page_num + 1}")
                    else:
                        raise e
                
                # Attempt OCR-based table extraction
                ocr_tables = self._ocr_tables_from_image(img)
                if ocr_tables:
                    for i, md_table in enumerate(ocr_tables, start=1):
                        md_content.append(f"\n\n## OCR Table {i}\n\n")
                        md_content.append(md_table + "\n")
            
            if text.strip():
                # Clean up and format the text
                cleaned_text = self._clean_text(text)
                md_content.append(cleaned_text)
            else:
                md_content.append("*No text content found on this page*")
        
        doc.close()
        return "".join(md_content)
    
    def extract_with_pdfplumber_and_ocr(self, pdf_path: str) -> str:
        """Extract text using pdfplumber with OCR fallback for image-based PDFs."""
        md_content = []
        
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages):
                # Add page separator with page number
                if page_num > 0:
                    md_content.append(f"\n\n---\n\n# Page {page_num + 1}\n\n")
                else:
                    md_content.append(f"# Page {page_num + 1}\n\n")
                
                # Extract text
                text = page.extract_text()
                
                # If no text was extracted, try OCR
                if not text and OCR_AVAILABLE:
                    print(f"Page {page_num + 1} has no extractable text, attempting OCR...")
                    # Note: pdfplumber OCR integration is complex and requires additional setup
                    # For now, we'll rely on PyMuPDF for OCR extraction
                
                if text:
                    # Clean up the text
                    cleaned_text = self._clean_text(text)
                    md_content.append(cleaned_text)
                else:
                    md_content.append("*No text content found on this page*")
                
                # Extract tables
                tables = page.extract_tables()
                if tables:
                    for i, table in enumerate(tables):
                        md_content.append(f"\n\n## Table {i + 1}\n\n")
                        md_content.append(self._table_to_markdown(table))
        
        return "".join(md_content)
    
    def extract_with_pypdf2(self, pdf_path: str) -> str:
        """Extract text using PyPDF2."""
        reader = PdfReader(pdf_path)
        md_content = []
        
        for page_num, page in enumerate(reader.pages):
            # Add page separator with page number
            if page_num > 0:
                md_content.append(f"\n\n---\n\n# Page {page_num + 1}\n\n")
            else:
                md_content.append(f"# Page {page_num + 1}\n\n")
            
            text = page.extract_text()
            if text:
                # Clean up the text
                cleaned_text = self._clean_text(text)
                md_content.append(cleaned_text)
            else:
                md_content.append("*No text content found on this page*")
        
        return "".join(md_content)
    
    def _clean_text(self, text: str) -> str:
        """Clean and format extracted text."""
        # Remove excessive whitespace
        text = re.sub(r'[ \t]+', ' ', text)
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Split into lines for processing
        lines = text.split('\n')
        cleaned_lines = []
        in_code_block = False
        
        for line in lines:
            stripped_line = line.strip()
            if not stripped_line:
                if not cleaned_lines or cleaned_lines[-1] != '':
                    cleaned_lines.append('')
                continue
            
            # Headings
            if stripped_line.isupper() and len(stripped_line) < 50:
                cleaned_lines.append(f"## {stripped_line.title()}")
                continue
            if re.match(r'^[0-9]+\.\s', stripped_line):
                cleaned_lines.append(f"### {stripped_line}")
                continue
            if re.match(r'^[0-9]+\.[0-9]+\.?\s', stripped_line):
                cleaned_lines.append(f"#### {stripped_line}")
                continue
            
            # Bullets
            if self.detect_bullets and re.match(r'^(?:[-*•·]|\d+\))\s+', stripped_line):
                cleaned_lines.append('- ' + re.sub(r'^(?:[-*•·]|\d+\))\s+', '', stripped_line))
                continue
            
            # Code block heuristic
            if self.detect_code_blocks:
                looks_like_code = bool(re.search(r'[{};<>]|\b(def|class|import|from|if|for|while|return|var|let|const|function)\b', stripped_line))
                if looks_like_code and not in_code_block:
                    cleaned_lines.append('```')
                    in_code_block = True
                elif in_code_block and not looks_like_code:
                    cleaned_lines.append('```')
                    in_code_block = False
            
            cleaned_lines.append(line)
        
        if in_code_block:
            cleaned_lines.append('```')
        
        # Join lines and remove excessive blank lines at the end
        result = "\n".join(cleaned_lines).strip()
        return result

    def _ensure_assets_dir(self, pdf_path: str) -> pathlib.Path:
        """Ensure an assets directory exists for a given PDF, e.g., assets/<pdf_stem>."""
        pdf_stem = pathlib.Path(pdf_path).stem
        target = self.assets_root / pdf_stem
        target.mkdir(parents=True, exist_ok=True)
        return target

    def _relative_asset_path(self, path: pathlib.Path) -> str:
        """Return a path string relative to the project root for markdown linking."""
        try:
            return str(path.relative_to(pathlib.Path.cwd()))
        except Exception:
            return str(path)

    def _ocr_tables_from_image(self, img: Image.Image) -> List[str]:
        """Detect table-like structures from OCR TSV and build markdown tables (heuristic)."""
        if not OCR_AVAILABLE:
            return []
        try:
            if TesseractOutput is None:
                tsv = pytesseract.image_to_data(img)
                rows = [r.split('\t') for r in tsv.splitlines() if r.strip()]
                if not rows:
                    return []
                header = rows[0]
                data = rows[1:]
                # Normalize
                words = []
                for r in data:
                    if len(r) >= 12 and r[11].strip():
                        try:
                            words.append({
                                'text': r[11],
                                'left': int(r[6]),
                                'top': int(r[7]),
                                'width': int(r[8]),
                                'height': int(r[9]),
                            })
                        except Exception:
                            continue
            else:
                df = pytesseract.image_to_data(img, output_type=TesseractOutput.DATAFRAME)  # type: ignore
                df = df.dropna(subset=['text'])  # type: ignore
                df = df[df['conf'].astype(float) > 40]  # type: ignore
                words = []
                for _, r in df.iterrows():  # type: ignore
                    t = str(r.get('text', '')).strip()
                    if not t:
                        continue
                    words.append({
                        'text': t,
                        'left': int(r.get('left', 0)),
                        'top': int(r.get('top', 0)),
                        'width': int(r.get('width', 0)),
                        'height': int(r.get('height', 0)),
                    })
            if not words:
                return []
            # Group words into rows by y proximity
            words.sort(key=lambda w: (w['top'], w['left']))
            rows = []
            row_tol = 10
            current_top = None
            for w in words:
                if current_top is None or abs(w['top'] - current_top) > row_tol:
                    rows.append([w])
                    current_top = w['top']
                else:
                    rows[-1].append(w)
            # Determine columns by clustering x positions
            lefts = sorted({w['left'] for r in rows for w in r})
            columns = []
            col_tol = 40
            for x in lefts:
                if not columns or abs(x - columns[-1]) > col_tol:
                    columns.append(x)
            num_cols = min(max(len(columns), 1), 8)
            # Build table rows
            md_rows = []
            for r in rows:
                cells = [''] * num_cols
                for w in r:
                    idx = min(range(num_cols), key=lambda i: abs(w['left'] - columns[i]))
                    cells[idx] = (cells[idx] + ' ' + w['text']).strip() if cells[idx] else w['text']
                md_rows.append(cells)
            # Markdown table
            header = md_rows[0]
            table_md = []
            table_md.append('| ' + ' | '.join([c or ' ' for c in header]) + ' |')
            table_md.append('|' + '|'.join([' --- ' for _ in header]) + '|')
            for r in md_rows[1:]:
                table_md.append('| ' + ' | '.join([c or ' ' for c in r]) + ' |')
            return ['\n'.join(table_md)]
        except Exception:
            return []
    
    def _table_to_markdown(self, table: List[List[Optional[str]]]) -> str:
        """Convert a table to Markdown format."""
        if not table or not table[0]:
            return ""
        
        # Create markdown table
        md_table = []
        
        # Process header row
        header = table[0]
        md_table.append("| " + " | ".join([str(cell) if cell else "" for cell in header]) + " |")
        md_table.append("|" + "|".join([" --- " for _ in header]) + "|")
        
        # Process data rows
        for row in table[1:]:
            if row:
                md_table.append("| " + " | ".join([str(cell) if cell else "" for cell in row]) + " |")
        
        return "\n".join(md_table)
    
    def extract_pdf_to_markdown(self, pdf_path: str, method: str = "auto") -> str:
        """
        Extract PDF content and convert to Markdown.
        
        Args:
            pdf_path: Path to the PDF file
            method: Extraction method ("pymupdf", "pdfplumber", "pypdf2", or "auto")
        
        Returns:
            Markdown formatted content
        """
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        if method == "auto":
            # Try libraries in order of preference
            if PymuPDF_AVAILABLE:
                method = "pymupdf"
            elif PDFPLUMBER_AVAILABLE:
                method = "pdfplumber"
            elif PyPDF2_AVAILABLE:
                method = "pypdf2"
            else:
                raise Exception("No PDF processing libraries available")
        
        print(f"Extracting {pdf_path} using {method}...")
        
        if method == "pymupdf" and PymuPDF_AVAILABLE:
            return self.extract_with_pymupdf_and_ocr(pdf_path)
        elif method == "pdfplumber" and PDFPLUMBER_AVAILABLE:
            return self.extract_with_pdfplumber_and_ocr(pdf_path)
        elif method == "pypdf2" and PyPDF2_AVAILABLE:
            return self.extract_with_pypdf2(pdf_path)
        else:
            raise ValueError(f"Unsupported extraction method: {method}")
    
    def process_multiple_pdfs(self, pdf_files: List[str], output_dir: str = None) -> Dict[str, str]:
        """
        Process multiple PDF files and convert them to Markdown.
        
        Args:
            pdf_files: List of PDF file paths
            output_dir: Directory to save Markdown files (if None, saves beside PDFs)
        
        Returns:
            Dictionary mapping PDF filenames to their Markdown content
        """
        results = {}
        
        for pdf_file in pdf_files:
            try:
                # Extract content
                md_content = self.extract_pdf_to_markdown(pdf_file)
                results[pdf_file] = md_content
                
                # Save to file
                pdf_path = pathlib.Path(pdf_file)
                if output_dir:
                    output_path = pathlib.Path(output_dir) / (pdf_path.stem + ".md")
                else:
                    output_path = pdf_path.with_suffix(".md")
                
                output_path.write_text(md_content, encoding="utf-8")
                print(f"Successfully saved Markdown to {output_path}")
                
            except Exception as e:
                print(f"Error processing {pdf_file}: {e}")
                results[pdf_file] = f"Error: {e}"
        
        return results


def main():
    """Main function with CLI argument parsing."""
    parser = argparse.ArgumentParser(description="Extract PDF content to Markdown with OCR support")
    parser.add_argument("pdf_files", nargs="*", help="PDF files to process")
    parser.add_argument("--no-images", action="store_true", help="Disable page image export")
    parser.add_argument("--method", choices=["pymupdf", "pdfplumber", "pypdf2", "auto"], 
                        default="auto", help="Extraction method to use")
    parser.add_argument("--input-dir", type=Path, default=Path("."), 
                        help="Directory containing PDF files")
    parser.add_argument("--lang", type=str, default=None,
                        help="OCR language code (e.g., 'eng', 'swe', 'eng+swe')")
    
    args = parser.parse_args()
    
    # Determine PDF files to process
    if args.pdf_files:
        pdf_files = args.pdf_files
    else:
        # Find all PDF files in the input directory
        pdf_files = [f.name for f in args.input_dir.glob("*.pdf")]
        if not pdf_files:
            print(f"[warn] No PDF files found in {args.input_dir}")
            return
    
    # Create extractor instance
    try:
        extractor = OCRPDFToMarkdownExtractor()
        # Apply CLI options
        extractor.save_images = not args.no_images
        extractor.ocr_language = args.lang
    except Exception as e:
        print(f"Failed to initialize extractor: {e}")
        return
    
    # Process each PDF file
    for pdf_name in pdf_files:
        pdf_path = args.input_dir / pdf_name
        if not pdf_path.exists():
            print(f"[warn] {pdf_path} not found, skipping")
            continue
        
        try:
            # Extract content and convert to Markdown
            md_content = extractor.extract_pdf_to_markdown(str(pdf_path), method=args.method)
            
            # Save to Markdown file
            output_path = pdf_path.with_suffix(".md")
            output_path.write_text(md_content, encoding="utf-8")
            print(f"[info] Successfully converted {pdf_name} to {output_path}")
            
        except Exception as e:
            print(f"[error] Failed processing {pdf_path}: {e}")


if __name__ == "__main__":
    main()
