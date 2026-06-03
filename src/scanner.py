# src/scanner.py
import logging
from pathlib import Path
from datetime import datetime

logger = logging.getLogger(__name__)

def scan_directory(source_path: str) -> list[dict]:
    """
    Recursively scan a directory and return metadata for every file.
    Directories themselves are skipped — only files are returned.
    """
    source = Path(source_path)

    if not source.exists():
        raise FileNotFoundError(f"Source directory not found: {source_path}")
    if not source.is_dir():
        raise NotADirectoryError(f"Source path is not a directory: {source_path}")

    files = []

    for file_path in source.rglob("*"):
        if not file_path.is_file():
            continue  # skip subdirectories

        try:
            stat = file_path.stat()
            files.append({
                "name": file_path.name,
                "extension": file_path.suffix.lower(),  # normalize to lowercase
                "size_bytes": stat.st_size,
                "created_at": datetime.fromtimestamp(stat.st_ctime).isoformat(),
                "modified_at": datetime.fromtimestamp(stat.st_mtime).isoformat(),
                "full_path": str(file_path.resolve()),
            })
            logger.debug(f"Scanned: {file_path.name}")

        except PermissionError:
            logger.warning(f"Permission denied — skipping: {file_path}")
        except Exception as e:
            logger.error(f"Unexpected error scanning {file_path}: {e}")

    logger.info(f"Scan complete. {len(files)} files found in '{source_path}'")
    return files