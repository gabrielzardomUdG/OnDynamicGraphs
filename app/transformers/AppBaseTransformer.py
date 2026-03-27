from abc import ABC, abstractmethod
from typing import TypeVar, Generic

import pandas as pd

T = TypeVar("T")
U = TypeVar("U")

class AppBaseTransformer(ABC, Generic[T, U]):

    @abstractmethod
    def transform(self, data: pd.DataFrame) -> list[pd.DataFrame]:
        """Transforms input data from type T to type U."""
        ...
