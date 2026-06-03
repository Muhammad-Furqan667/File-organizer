# src/categorizer.py
import logging
from config import CATEGORY_MAP, DEFAULT_CATEGORY

logger = logging.getLogger(__name__)

def categorize_all(files: list[dict]) -> list[dict]:
    categorized_files = []
    for file in files:
        ext = file["extension"]
        category = CATEGORY_MAP.get(ext, DEFAULT_CATEGORY)
        file_copy = file.copy()
        file_copy["category"] = category
        categorized_files.append(file_copy)
    logger.info(f"Categorized {len(categorized_files)} files.")
    return categorized_files
