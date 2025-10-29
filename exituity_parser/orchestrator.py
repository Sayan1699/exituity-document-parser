
import json, os, glob
from typing import List, Optional
from .models import ParsedDocument
from .parsers.base import BaseParser
from .parsers.pdf_parser import PDFParser
from .parsers.docx_parser import DOCXParser
from .parsers.xlsx_parser import XLSXParser
from .parsers.txt_parser import TXTParser
from .parsers.image_parser import ImageParser

PARSERS: List[BaseParser] = [
    PDFParser(),
    DOCXParser(),
    XLSXParser(),
    TXTParser(),
    ImageParser(),
]

def parse_file(path: str) -> Optional[ParsedDocument]:
    for p in PARSERS:
        try:
            if p.can_handle(path):
                return p.parse(path)
        except Exception:
            continue
    return None

def parse_directory(dir_path: str) -> List[ParsedDocument]:
    results: List[ParsedDocument] = []
    for ext in ("*.pdf","*.docx","*.xlsx","*.xls","*.txt","*.md","*.png","*.jpg","*.jpeg","*.bmp","*.tiff"):
        for f in glob.glob(os.path.join(dir_path, ext)):
            pd = parse_file(f)
            if pd:
                results.append(pd)
    return results
