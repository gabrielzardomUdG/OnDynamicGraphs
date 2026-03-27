from abc import ABC, abstractmethod
from typing import Any


class AppBaseWriter(ABC):

    @abstractmethod
    def write(self, *args: Any, **kwargs: Any) -> Any:
        """Reads a single logical section (e.g. a row, a node, a record)."""
        ...

