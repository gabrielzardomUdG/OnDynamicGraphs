import sys
import logging

class LoggerMixin:

    def __init__(self):
        self._logger = None

    @property
    def logger(self):
        if not hasattr(self, '_logger'):
            self._logger = logging.getLogger(self.__class__.__name__)
            self._logger.setLevel(logging.DEBUG)

            if not self._logger.handlers:
                formatter = logging.Formatter(
                    "[%(asctime)s] %(levelname)s - %(name)s: %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S"
                )

                # INFO and DEBUG → stdout (gray/white)
                stdout_handler = logging.StreamHandler(sys.stdout)
                stdout_handler.setLevel(logging.DEBUG)
                stdout_handler.addFilter(lambda record: record.levelno < logging.ERROR)
                stdout_handler.setFormatter(formatter)

                # ERROR and above → stderr (red)
                stderr_handler = logging.StreamHandler(sys.stderr)
                stderr_handler.setLevel(logging.ERROR)
                stderr_handler.setFormatter(formatter)

                self._logger.addHandler(stdout_handler)
                self._logger.addHandler(stderr_handler)

        return self._logger

    def log(self, message: str, level: int = logging.INFO) -> None:
        self.logger.log(level, message)