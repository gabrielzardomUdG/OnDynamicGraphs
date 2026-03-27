from pathlib import Path
from app.errors.AppControlledError import AppControlledError


class PathValidator:

    @staticmethod
    def _normalize(path: str | Path) -> Path:
        if path is None:
            raise TypeError("Path cannot be None")

        if isinstance(path, str):
            if not path.strip():
                raise AppControlledError("Path cannot be empty nor whitespace")
            path = Path(path)

        if not isinstance(path, Path):
            raise TypeError(
                f"path must be a str or pathlib.Path, got {type(path)}"
            )

        return path.expanduser()

    @staticmethod
    def does_path_exists(path: str | Path) -> Path:
        path = PathValidator._normalize(path)
        if not path.exists():
            raise FileNotFoundError(f"Path does not exist: {path}")
        return path