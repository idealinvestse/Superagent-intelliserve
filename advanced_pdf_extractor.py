#!/usr/bin/env python3
"""
Advanced PDF to Markdown Extractor

This script extracts content from PDF files and converts them to Markdown format.
It uses multiple libraries (PyMuPDF, pdfplumber, PyPDF2) to maximize extraction quality.
"""

import os
import pathlib
from typing import List, Dict, Optional
import re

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


class PDFToMarkdownExtractor:
    """A class to extract PDF content and convert it to Markdown format."""
    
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
        
        # Formatting options
        self.detect_code_blocks = True
        self.detect_bullets = True
    
    def extract_with_pymupdf(self, pdf_path: str) -> str:
        """Extract text using PyMuPDF (fitz) - best for preserving formatting."""
        doc = fitz.open(pdf_path)
        md_content = []
        
        for page_num in range(len(doc)):
            page = doc.load_page(page_num)
            
            # Extract text
            text = page.get_text("text")
            
            # Extract images
            image_list = page.get_images()
            
            # Add page separator
            if page_num > 0:
                md_content.append("\n\n---\n\n")
            
            # Process text
            if text.strip():
                # Convert common formatting
                text = self._convert_to_markdown(text)
                md_content.append(text)
            
            # Add image references if any
            if image_list:
                md_content.append(f"\n\n*Page contains {len(image_list)} image(s)*")
        
        doc.close()
        return "".join(md_content)
    
    def extract_with_pdfplumber(self, pdf_path: str) -> str:
        """Extract text using pdfplumber - good for table extraction."""
        md_content = []
        
        with pdfplumber.open(pdf_path) as pdf:
            for page_num, page in enumerate(pdf.pages):
                # Add page separator
                if page_num > 0:
                    md_content.append("\n\n---\n\n")
                
                # Extract text
                text = page.extract_text()
                if text:
                    text = self._convert_to_markdown(text)
                    md_content.append(text)
                
                # Extract tables
                tables = page.extract_tables()
                if tables:
                    for table in tables:
                        md_content.append(self._table_to_markdown(table))
        
        return "".join(md_content)
    
    def extract_with_pypdf2(self, pdf_path: str) -> str:
        """Extract text using PyPDF2 - fallback option."""
        reader = PdfReader(pdf_path)
        md_content = []
        
        for page_num, page in enumerate(reader.pages):
            # Add page separator
            if page_num > 0:
                md_content.append("\n\n---\n\n")
            
            text = page.extract_text()
            if text:
                text = self._convert_to_markdown(text)
                md_content.append(text)
        
        return "".join(md_content)
    
    def _convert_to_markdown(self, text: str) -> str:
        """Convert plain text to Markdown format."""
        text = re.sub(r'\n{3,}', '\n\n', text)
        
        # Handle headers (lines in all caps or bold-like formatting)
        lines = text.split('\n')
        processed_lines = []
        in_code_block = False
        
        for line in lines:
            stripped_line = line.strip()
            if not stripped_line:
                processed_lines.append(line)
                continue
                
            # Check if line looks like a header
            if stripped_line.isupper() and len(stripped_line) < 100:
                # Convert to markdown header (level 2)
                processed_lines.append(f"## {stripped_line.title()}")
            elif re.match(r'^[0-9]+\.\s', stripped_line):
                # Handle numbered sections as headers
                processed_lines.append(f"### {stripped_line}")
            elif re.match(r'^[0-9]+\.[0-9]+\.?\s', stripped_line):
                # Handle sub-numbered sections
                processed_lines.append(f"#### {stripped_line}")
            elif self.detect_bullets and re.match(r'^(?:[-*•·]|\d+\))\s+', stripped_line):
                # Handle bullet points
                processed_lines.append('- ' + re.sub(r'^(?:[-*•·]|\d+\))\s+', '', stripped_line))
            elif self.detect_code_blocks:
                # Simple code block detection
                looks_like_code = bool(re.search(r'[{};<>]|\b(def|class|import|from|if|for|while|return|var|let|const|function)\b', stripped_line))
                if looks_like_code and not in_code_block:
                    processed_lines.append('```')
                    in_code_block = True
                elif in_code_block and not looks_like_code:
                    processed_lines.append('```')
                    in_code_block = False
                processed_lines.append(line)
            else:
                processed_lines.append(line)
        
        if in_code_block:
            processed_lines.append('```')
        
        return "\n".join(processed_lines)
    
    def _table_to_markdown(self, table: List[List[Optional[str]]]) -> str:
        """Convert a table to Markdown format."""
        if not table:
            return ""
        
        # Create markdown table
        md_table = []
        
        # Add header
        if table[0]:
            md_table.append("| " + " | ".join([str(cell) if cell else "" for cell in table[0]]) + " |")
            md_table.append("|" + "|".join([" --- " for _ in table[0]]) + "|")
        
        # Add rows
        for row in table[1:]:
            if row:
                md_table.append("| " + " | ".join([str(cell) if cell else "" for cell in row]) + " |")
        
        return "\n" + "\n".join(md_table) + "\n"
    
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
            return self.extract_with_pymupdf(pdf_path)
        elif method == "pdfplumber" and PDFPLUMBER_AVAILABLE:
            return self.extract_with_pdfplumber(pdf_path)
        elif method == "pypdf2" and PyPDF2_AVAILABLE:
            return self.extract_with_pypdf2(pdf_path)
        else:
            raise ValueError(f"Unsupported extraction method: {method}")
    
    def process_multiple_pdfs(self, pdf_files: List[str], output_dir: Optional[str] = None) -> Dict[str, str]:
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
    """Main function to process PDF files."""
    # PDF files in the current directory
    PDF_FILES = ["dokumentation.pdf", "grok_report.pdf"]
    
    # Create extractor instance
    try:
        extractor = PDFToMarkdownExtractor()
    except Exception as e:
        print(f"Failed to initialize extractor: {e}")
        return
    
    # Process each PDF file
    for pdf_name in PDF_FILES:
        pdf_path = pathlib.Path(pdf_name)
        if not pdf_path.exists():
            print(f"[warn] {pdf_path} not found, skipping")
            continue
        
        try:
            # Extract content and convert to Markdown
            md_content = extractor.extract_pdf_to_markdown(str(pdf_path))
            
            # Save to Markdown file
            output_path = pdf_path.with_suffix(".md")
            output_path.write_text(md_content, encoding="utf-8")
            print(f"[info] Successfully converted {pdf_name} to {output_path}")
            
        except Exception as e:
            print(f"[error] Failed processing {pdf_path}: {e}")


if __name__ == "__main__":
    main()
