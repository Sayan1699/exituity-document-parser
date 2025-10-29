
from abc import ABC, abstractmethod
from typing import Optional
from ..models import ParsedDocument

class BaseParser(ABC):
    @abstractmethod
    def can_handle(self, path: str) -> bool: ...
    @abstractmethod
    def parse(self, path: str) -> Optional[ParsedDocument]: ...
