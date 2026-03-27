import pandas as pd
from dataclasses import dataclass
from typing import Any

from app.dtos.SimpleEdgeDto import SimpleEdgeDTO
from app.transformers.AppBaseTransformer import AppBaseTransformer


class DataFrameToEdgeTransformer(AppBaseTransformer[pd.DataFrame, list[SimpleEdgeDTO]]):

    def __init__(self, from_col: str, to_col: str, data_cols: list[str] = None):
        self.from_col = from_col
        self.to_col = to_col
        self.data_cols = data_cols  # columns to include in edge data, None = all remaining

    def transform(self, data: pd.DataFrame) -> list[SimpleEdgeDTO]:
        edges = []

        # if no data_cols specified, use all columns except from and to
        cols = self.data_cols or [c for c in data.columns if c not in (self.from_col, self.to_col)]

        for _, row in data.iterrows():
            edge = SimpleEdgeDTO(
                from_node=row[self.from_col],
                to_node=row[self.to_col],
                data={col: row[col] for col in cols}
            )
            edges.append(edge)

        return edges