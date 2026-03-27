from abc import ABC, abstractmethod
from typing import Any


class AppBaseReader(ABC):

    @abstractmethod
    def have_ended(self) -> bool:
        """Returns True if the reader has no more data to read."""
        ...

    @abstractmethod
    def read_section(self, *args: Any, **kwargs: Any) -> Any:
        """Reads a single logical section (e.g. a row, a node, a record)."""
        ...

    @abstractmethod
    def read_next_chunk(self) -> Any:
        """Reads the next chunk of data (e.g. a DataFrame, a list of rows)."""
        ...

    @abstractmethod
    def reset(self) -> None:
        """Resets the reader back to the beginning."""
        ...