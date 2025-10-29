
from typing import Optional, List
from ..models import ParsedDocument, Metadata, Page, Table, TableCell
from ..utils import file_ext
import os

class XLSXParser:
    def can_handle(self, path: str) -> bool:
        return file_ext(path) in [".xlsx", ".xls"]

    def parse(self, path: str) -> Optional[ParsedDocument]:
        try:
            import pandas as pd
        except Exception:
            return None

        xls = pd.ExcelFile(path)
        pages = [Page(number=i+1, text=f"Sheet: {name}") for i, name in enumerate(xls.sheet_names)]
        tables = []
        for i, name in enumerate(xls.sheet_names, start=1):
            df = xls.parse(name)
            rows, cols = df.shape
            tbl = Table(page=i, n_rows=rows, n_cols=cols, source="pandas", confidence=0.9)
            for r_idx in range(rows):
                for c_idx, col_name in enumerate(df.columns):
                    val = df.iloc[r_idx, c_idx]
                    if pd.isna(val):
                        sval = ""
                    else:
                        sval = str(val)
                    tbl.cells.append(TableCell(row=r_idx, col=c_idx, text=sval))
            tables.append(tbl)

        meta = Metadata(
            file_name=os.path.basename(path),
            file_type="xlsx",
            size_bytes=os.path.getsize(path),
            pages=len(pages),
            extraction_confidence=0.9 if tables else 0.3,
            extra={"sheets": xls.sheet_names}
        )
        return ParsedDocument(metadata=meta, pages=pages, tables=tables)
