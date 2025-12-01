# app/file_validation.py

from pathlib import Path
from typing import Tuple


class FileValidator:
    def validate_path(self, path_str: str) -> Tuple[bool, str]:
        path = Path(path_str)

        if not path.exists():
            return False, "Path does not exist"

        if path.is_dir():
            return True, "Directory is valid"

        if path.is_file() and path.suffix.lower() == ".zip":
            return True, "ZIP archive is valid"

        return False, "Path must be a directory or .zip archive"
