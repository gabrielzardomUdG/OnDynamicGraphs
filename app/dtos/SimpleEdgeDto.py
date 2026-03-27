from dataclasses import dataclass
from typing import Any


@dataclass
class SimpleEdgeDTO:
    from_node: str
    to_node: str
    data: dict[str, Any]
