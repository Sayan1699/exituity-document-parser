
from typing import Optional
from ..models import ParsedDocument, Metadata, Page
from ..utils import file_ext
import os

SUPPORTED = [".png", ".jpg", ".jpeg", ".bmp", ".tiff"]

class ImageParser:
    def can_handle(self, path: str) -> bool:
        return file_ext(path) in SUPPORTED

    def parse(self, path: str) -> Optional[ParsedDocument]:
        text = ""
        confidence = 0.4
        ocr_used = False
        try:
            from PIL import Image
            img = Image.open(path)
            try:
                import pytesseract
                ocr = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)
                words = []
                confs = []
                for i in range(len(ocr["text"])):
                    w = ocr["text"][i]
                    if w and w.strip():
                        words.append(w.strip())
                        try:
                            confs.append(float(ocr["conf"][i]))
                        except Exception:
                            pass
                text = " ".join(words)
                if confs:
                    valid = [c for c in confs if c >= 0]
                    confidence = max(0.1, min(0.99, (sum(valid) / (len(valid) or 1)) / 100.0))
                else:
                    confidence = 0.6 if text else 0.3
                ocr_used = True
            except Exception:
                text = ""
                confidence = 0.3
        except Exception:
            return None

        pages = [Page(number=1, text=text)]
        meta = Metadata(
            file_name=os.path.basename(path),
            file_type="image",
            size_bytes=os.path.getsize(path),
            pages=1,
            extraction_confidence=confidence,
            extra={"ocr_used": ocr_used}
        )
        return ParsedDocument(metadata=meta, pages=pages, tables=[])
