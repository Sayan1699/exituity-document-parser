
from typing import Optional, List
from ..models import ParsedDocument, Metadata, Page, Table, TableCell
from ..utils import file_ext
import os

class PDFParser:
    def can_handle(self, path: str) -> bool:
        return file_ext(path) == ".pdf"

    def parse(self, path: str) -> Optional[ParsedDocument]:
        try:
            import pdfplumber
        except Exception:
            return None

        pages: List[Page] = []
        tables: List[Table] = []
        with pdfplumber.open(path) as pdf:
            for i, p in enumerate(pdf.pages, start=1):
                text = p.extract_text() or ""
                pages.append(Page(number=i, text=text))
                try:
                    extracted = p.extract_tables() or []
                    for tbl in extracted:
                        n_rows = len(tbl)
                        n_cols = max((len(r) for r in tbl), default=0)
                        t = Table(page=i, n_rows=n_rows, n_cols=n_cols, source="pdfplumber", confidence=0.75)
                        for r_idx, row in enumerate(tbl):
                            for c_idx, cell in enumerate(row):
                                t.cells.append(TableCell(row=r_idx, col=c_idx, text=(cell or "").strip()))
                        if n_rows and n_cols:
                            tables.append(t)
                except Exception:
                    pass

            meta = Metadata(
                file_name=os.path.basename(path),
                file_type="pdf",
                size_bytes=os.path.getsize(path),
                pages=len(pdf.pages),
                extraction_confidence=0.8 if pages else 0.2,
                extra={"producer": (pdf.metadata or {}).get("Producer") if hasattr(pdf, "metadata") else None}
            )

        return ParsedDocument(metadata=meta, pages=pages, tables=tables)
