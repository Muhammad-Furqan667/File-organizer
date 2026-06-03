# src/organizer.py
import logging
import shutil
from pathlib import Path

logger = logging.getLogger(__name__)


def _resolve_collision(destination: Path) -> Path:
    """If destination file already exists, append _1, _2, etc. until unique."""
    if not destination.exists():
        return destination

    stem = destination.stem
    suffix = destination.suffix
    parent = destination.parent
    counter = 1

    while True:
        new_name = f"{stem}_{counter}{suffix}"
        candidate = parent / new_name
        if not candidate.exists():
            return candidate
        counter += 1


def organize_files(
    categorized_files: list[dict],
    output_path: str,
    dry_run: bool = False
) -> list[dict]:
    """
    Move files into category subdirectories under output_path.
    Returns a move log: list of dicts with original_path, new_path, status.
    """
    output = Path(output_path)
    move_log = []

    for file in categorized_files:
        category_dir = output / file["category"]
        destination = _resolve_collision(category_dir / file["name"])

        log_entry = {
            "name": file["name"],
            "category": file["category"],
            "original_path": file["full_path"],
            "new_path": str(destination.resolve()),
            "size_bytes": file["size_bytes"],
            "modified_at": file["modified_at"],
            "status": None,
        }

        if dry_run:
            log_entry["status"] = "dry_run"
            logger.info(f"[DRY RUN] Would move: {file['name']} -> {destination}")
        else:
            try:
                category_dir.mkdir(parents=True, exist_ok=True)
                shutil.move(file["full_path"], destination)
                log_entry["status"] = "moved"
                logger.info(f"Moved: {file['name']} -> {file['category']}/")
            except PermissionError:
                log_entry["status"] = "error_permission"
                logger.error(f"Permission denied moving: {file['name']}")
            except Exception as e:
                log_entry["status"] = f"error: {e}"
                logger.error(f"Failed to move {file['name']}: {e}")

        move_log.append(log_entry)

    return move_log