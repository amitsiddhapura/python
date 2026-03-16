"""Utility functions for organizing files on the Desktop."""

from __future__ import annotations

import logging
import os
from pathlib import Path
import shutil
from typing import Iterable, Optional


LOGGER = logging.getLogger(__name__)


def _ensure_dir(path: Path) -> Path:
    """Ensure the directory exists and return its path."""

    path.mkdir(parents=True, exist_ok=True)
    return path


def _resolve_desktop_path(desktop_path: Optional[Path] = None) -> Path:
    """Resolve the desktop path for the current user.

    If `desktop_path` is provided it is returned verbatim (after being expanded).
    Otherwise we resolve a platform-appropriate desktop folder.
    """

    if desktop_path is not None:
        return Path(desktop_path).expanduser().resolve()

    home = Path.home()
    # Common desktop folder names
    candidates = [home / "Desktop", home / "desktop"]

    for candidate in candidates:
        if candidate.is_dir():
            return candidate.resolve()

    raise FileNotFoundError("Could not find a Desktop folder for the current user.")


def _move_files(src: Path, dst: Path, extensions: Iterable[str]) -> int:
    """Move files from src to dst if they match one of the extensions.

    Returns the number of files moved.
    """

    dst = _ensure_dir(dst)
    moved = 0

    for item in src.iterdir():
        if not item.is_file():
            continue

        if item.suffix.lower() in extensions:
            target = dst / item.name
            # Avoid overwriting existing files by adding a numeric suffix.
            counter = 1
            while target.exists():
                target = dst / f"{item.stem}_{counter}{item.suffix}"
                counter += 1

            shutil.move(str(item), str(target))
            moved += 1
            LOGGER.debug("Moved %s -> %s", item, target)

    return moved


def organize_desktop(
    desktop_path: Optional[Path] = None,
    images_dir_name: str = "images",
    documents_dir_name: str = "documents",
    zips_dir_name: str = "zips",
) -> dict[str, int]:
    """Organize the Desktop folder into images/documents/zips.

    Moves all image files into `images_dir_name`, all document files into
    `documents_dir_name`, and all zip archives into `zips_dir_name`.

    Returns a dict mapping folder names to the number of files moved.
    """

    desktop = _resolve_desktop_path(desktop_path)

    images_dir = desktop / images_dir_name
    documents_dir = desktop / documents_dir_name
    zips_dir = desktop / zips_dir_name

    image_exts = {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".tiff", ".webp"}
    document_exts = {
        ".txt",
        ".pdf",
        ".doc",
        ".docx",
        ".xls",
        ".xlsx",
        ".ppt",
        ".pptx",
        ".odt",
        ".rtf",
    }
    zip_exts = {".zip", ".tar", ".tar.gz", ".tgz", ".rar", ".7z"}

    moved = {
        images_dir_name: _move_files(desktop, images_dir, image_exts),
        documents_dir_name: _move_files(desktop, documents_dir, document_exts),
        zips_dir_name: _move_files(desktop, zips_dir, zip_exts),
    }

    LOGGER.info(
        "Desktop organized: %s images, %s documents, %s archives",
        moved[images_dir_name],
        moved[documents_dir_name],
        moved[zips_dir_name],
    )

    return moved


def main() -> None:
    """Entry point when running file_operation.py as a script."""

    logging.basicConfig(
        format="%(asctime)s %(levelname)s %(message)s",
        level=logging.INFO,
    )

    try:
        moved = organize_desktop()
        print(
            "Organized desktop:",
            f"images={moved['images']}",
            f"documents={moved['documents']}",
            f"zips={moved['zips']}",
        )
    except Exception as exc:  # pylint: disable=broad-except
        LOGGER.exception("Failed to organize desktop")
        raise


if __name__ == "__main__":
    main()
