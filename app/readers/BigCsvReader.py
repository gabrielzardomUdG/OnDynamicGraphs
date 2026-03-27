import csv
from pathlib import Path

import pandas as pd

from app.readers.AppBaseReader import AppBaseReader
from app.utils.LoggerMixin import LoggerMixin
from app.utils.PathValidator import PathValidator


class BigCsvBaseReader(AppBaseReader, LoggerMixin):

    def __init__(self, file_path: Path | str, delimiter: str = ",", chunk_size: int = 100):
        self.reference_file: Path = PathValidator.does_path_exists(file_path)
        self.delimiter: str = delimiter
        self.chunk_size: int = chunk_size
        self.pivot_at_line: int = 0
        self.headers: list[str] = self.read_headers()
        self.ended : bool = False

    def __str__(self):
        return (
            f"BigCsvReader("
            f"reference_file: {self.reference_file}, "
            f"delimiter: '{self.delimiter}', "
            f"chunk_size: {self.chunk_size}, "
            f"pivot_at_line: {self.pivot_at_line}, "
            f"headers: {self.headers})"
            f"ended: {self.ended})"
        )

    def reset(self) -> None:
        self.ended = False
        self.pivot_at_line = 0
        return None

    def have_ended(self) -> bool:
        return self.ended

    def read_headers(self)->list[str]:
        df = pd.read_csv(self.reference_file, delimiter=self.delimiter, nrows=0)
        return df.columns.tolist()

    def read_section(self, from_row: int, to_row: int) -> pd.DataFrame:
        df = pd.read_csv(
            self.reference_file,
            delimiter=self.delimiter,
            skiprows=range(1, from_row),
            nrows=to_row - from_row
        )
        return df

    def read_next_chunk(self)->pd.DataFrame:

        if self.ended:
            return None

        from_row: int = self.pivot_at_line
        to_row: int = from_row + self.chunk_size

        df = pd.read_csv(
            self.reference_file,
            delimiter=self.delimiter,
            skiprows=range(1, from_row),
            nrows=self.chunk_size
        )

        self.pivot_at_line = to_row
        self.ended = len(df) < self.chunk_size
        self.log(f"Read a total of  : {self.pivot_at_line} lines")
        return df