from abc import ABC
from typing import Any

from app.pipelines.BasePIpeLine import BasePipeline
from app.utils.LoggerMixin import LoggerMixin


class AppBaseLoader(ABC, LoggerMixin):
    def __init__(self,  pipelines: list[BasePipeline]):
        self.pipelines = pipelines

    def run(self) -> Any:
        total_pipelines_to_run = len(self.pipelines)
        for i in range(0, total_pipelines_to_run):
            self.log(f"Running pipeline number : {i + 1} of {total_pipelines_to_run}")
            self.pipelines[i].run()
        return None