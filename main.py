# main.py
import argparse
import logging
import sys
from src.scanner import scan_directory
from src.categorizer import categorize_all
from src.organizer import organize_files
from src.reporter import generate_json_report, generate_html_report


def setup_logging(verbose: bool = False):
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler("organizer.log", encoding="utf-8"),
        ],
    )


def parse_args():
    parser = argparse.ArgumentParser(
        description="Intelligent File Organizer — automatically categorizes and moves files."
    )
    parser.add_argument("--source", required=True, help="Path to the directory you want to organize")
    parser.add_argument("--output", default="./output", help="Where to put organized files (default: ./output)")
    parser.add_argument("--reports", default="./reports", help="Where to save reports (default: ./reports)")
    parser.add_argument("--dry-run", action="store_true", help="Simulate without moving any files")
    parser.add_argument("--verbose", action="store_true", help="Enable debug logging")
    return parser.parse_args()


def main():
    args = parse_args()
    setup_logging(args.verbose)
    logger = logging.getLogger("main")

    logger.info("=" * 50)
    logger.info("File Organizer Starting")
    logger.info(f"Source: {args.source}")
    logger.info(f"Output: {args.output}")
    logger.info(f"Dry Run: {args.dry_run}")
    logger.info("=" * 50)

    # Pipeline
    files = scan_directory(args.source)
    categorized = categorize_all(files)
    move_log = organize_files(categorized, args.output, dry_run=args.dry_run)
    json_path = generate_json_report(move_log, args.reports)
    html_path = generate_html_report(move_log, args.reports)

    logger.info("Done.")
    logger.info(f"JSON Report: {json_path}")
    logger.info(f"HTML Report: {html_path}")


if __name__ == "__main__":
    main()