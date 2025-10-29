
from typing import Optional
from ..models import ParsedDocument, Metadata, Page
from ..utils import file_ext
import os

class TXTParser:
    def can_handle(self, path: str) -> bool:
        return file_ext(path) in [".txt", ".md"]

    def parse(self, path: str) -> Optional[ParsedDocument]:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
        pages = [Page(number=1, text=text)]
        meta = Metadata(
            file_name=os.path.basename(path),
            file_type="txt",
            size_bytes=os.path.getsize(path),
            pages=1,
            extraction_confidence=0.95 if text else 0.2,
            extra={}
        )
        return ParsedDocument(metadata=meta, pages=pages, tables=[])
