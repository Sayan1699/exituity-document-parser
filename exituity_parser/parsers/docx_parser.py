
from typing import Optional, List
from ..models import ParsedDocument, Metadata, Page, Table, TableCell
from ..utils import file_ext
import os

class DOCXParser:
    def can_handle(self, path: str) -> bool:
        return file_ext(path) in [".docx"]

    def parse(self, path: str) -> Optional[ParsedDocument]:
        try:
            import docx
        except Exception:
            return None

        doc = docx.Document(path)
        full_text = []
        pages = [Page(number=1, text="")]
        for para in doc.paragraphs:
            full_text.append(para.text)
        pages[0].text = "\n".join(full_text)

        tables = []
        for t in doc.tables:
            rows = len(t.rows)
            cols = len(t.columns)
            tbl = Table(page=1, n_rows=rows, n_cols=cols, source="docx", confidence=0.85)
            for r_idx, row in enumerate(t.rows):
                for c_idx, cell in enumerate(row.cells):
                    tbl.cells.append(TableCell(row=r_idx, col=c_idx, text=cell.text.strip()))
            if rows and cols:
                tables.append(tbl)

        meta = Metadata(
            file_name=os.path.basename(path),
            file_type="docx",
            size_bytes=os.path.getsize(path),
            pages=1,
            extraction_confidence=0.85 if pages else 0.2,
            extra={}
        )
        return ParsedDocument(metadata=meta, pages=pages, tables=tables)
