
from dataclasses import dataclass, field, asdict
from typing import List, Optional, Dict, Any

@dataclass
class TableCell:
    row: int
    col: int
    text: str

@dataclass
class Table:
    page: Optional[int]
    n_rows: int
    n_cols: int
    cells: List[TableCell] = field(default_factory=list)
    source: str = "unknown"
    confidence: float = 0.8

@dataclass
class Page:
    number: int
    text: str

@dataclass
class Metadata:
    file_name: str
    file_type: str
    size_bytes: int
    pages: int
    extraction_confidence: float = 0.8
    extra: Dict[str, Any] = field(default_factory=dict)

@dataclass
class ParsedDocument:
    metadata: Metadata
    pages: List[Page] = field(default_factory=list)
    tables: List[Table] = field(default_factory=list)

    def to_dict(self) -> Dict[str, Any]:
        d = {
            "metadata": asdict(self.metadata),
            "pages": [asdict(p) for p in self.pages],
            "tables": [
                {
                    "page": t.page,
                    "n_rows": t.n_rows,
                    "n_cols": t.n_cols,
                    "cells": [asdict(c) for c in t.cells],
                    "source": t.source,
                    "confidence": t.confidence,
                }
                for t in self.tables
            ],
        }
        return d
