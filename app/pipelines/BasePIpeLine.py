from abc import ABC, abstractmethod
from typing import Any

from app.transformers.AppBaseTransformer import AppBaseTransformer
from app.readers.AppBaseReader import AppBaseReader
from app.writers.AppBaseWriter import AppBaseWriter


class BasePipeline(ABC):
    def __init__(self, reader: AppBaseReader, transformers: list[AppBaseTransformer], writer: AppBaseWriter):
        self.reader = reader
        self.transformers = transformers
        self.writer = writer

    def run(self) -> Any:
        auxiliar_return : any = None
        self.reader.reset()
        while not self.reader.have_ended():
            chunk = self.reader.read_next_chunk()
            for transformer in self.transformers:  # applied in order
                chunk = transformer.transform(chunk)
            auxiliar_return = self.writer.write(chunk)
        return auxiliar_return
