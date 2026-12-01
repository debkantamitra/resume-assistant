
import re

from pathlib import Path
from datetime import datetime

from pypdf import PdfReader
from docx import Document

# Project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]

# Allowed directories
RESUMES_DIR = (PROJECT_ROOT / "data" / "resumes").resolve()
OUTPUT_DIR = (PROJECT_ROOT / "output").resolve()


def _resolve_path(filepath: str, allowed_root: Path) -> Path:
    """
    Resolve a file path and ensure it stays inside an allowed directory.

    Prevents path traversal and access outside the permitted directory.
    """

    if not isinstance(filepath, str) or not filepath.strip():
        raise ValueError("Filepath must be a non-empty string.")

    path = Path(filepath)

    if not path.is_absolute():
        path = PROJECT_ROOT / path

    resolved_path = path.resolve()

    if not resolved_path.is_relative_to(allowed_root):
        raise PermissionError(
            "Access outside the allowed directory is not permitted."
        )

    return resolved_path

def _error_response(message: str, error_type: str) -> dict:
    """Create a consistent error response."""

    return {
        "success": False,
        "data": None,
        "metadata": None,
        "error": {
            "type": error_type,
            "message": message
        }
    }



def read_file(filepath: str) -> dict:
    """
    Read a PDF, TXT or DOCX resume.

    Files can only be read from data/resumes/.
    """

    try:
        path = _resolve_path(filepath, RESUMES_DIR)

        if not path.exists():
            return _error_response(
                "File does not exist.",
                "FileNotFoundError"
            )

        if not path.is_file():
            return _error_response(
                "Provided path is not a file.",
                "IsADirectoryError"
            )

        extension = path.suffix.lower()

        if extension == ".txt":
            content = path.read_text(encoding="utf-8-sig")

        elif extension == ".pdf":
            reader = PdfReader(str(path))

            if reader.is_encrypted:
                raise ValueError("Password-protected PDFs are not supported.")

            content = "\n".join(
                page.extract_text() or ""
                for page in reader.pages
            )

        elif extension == ".docx":
            document = Document(str(path))

            paragraphs = [
                paragraph.text
                for paragraph in document.paragraphs
            ]

            tables = []

            for table in document.tables:
                for row in table.rows:
                    tables.append(
                        " | ".join(cell.text for cell in row.cells)
                    )

            content = "\n".join(paragraphs + tables)

        else:
            return _error_response(
                f"Unsupported file format: {extension}",
                "UnsupportedFileFormat"
            )

        stat = path.stat()

        metadata = {
            "filename": path.name,
            "extension": extension,
            "size_bytes": stat.st_size,
            "modified_at": datetime.fromtimestamp(
                stat.st_mtime
            ).isoformat(),
            "text_extracted": bool(content.strip())
        }

        return {
            "success": True,
            "data": {
                "content": content
            },
            "metadata": metadata,
            "error": None
        }

    except Exception as e:
        return _error_response(str(e), type(e).__name__)


def list_files(directory: str, extension: str = None) -> list:
    """
    List files inside the permitted resumes directory.

    Returns a list of file metadata dictionaries.
    """

    try:
        directory_path = _resolve_path(
            directory,
            RESUMES_DIR
        )

        if not directory_path.exists() or not directory_path.is_dir():
            return []

        if extension is not None:
            if not isinstance(extension, str):
                return []

            extension = extension.lower()

            if not extension.startswith("."):
                extension = "." + extension

        files = []

        for file_path in directory_path.iterdir():

            resolved_file = file_path.resolve()

            # Prevent following symlinks outside the allowed directory
            if not resolved_file.is_relative_to(RESUMES_DIR):
                continue

            if not resolved_file.is_file():
                continue

            file_extension = resolved_file.suffix.lower()

            if extension and file_extension != extension:
                continue

            stat = resolved_file.stat()

            files.append({
                "name": resolved_file.name,
                "path": str(resolved_file),
                "extension": file_extension,
                "size_bytes": stat.st_size,
                "modified_at": datetime.fromtimestamp(
                    stat.st_mtime
                ).isoformat()
            })

        return files

    except (OSError, ValueError):
        return []



def write_file(filepath: str, content: str) -> dict:
    """
    Write text content inside the permitted output directory.
    Creates parent directories if necessary.
    """

    try:
        if not isinstance(content, str):
            return _error_response(
                "Content must be a string.",
                "TypeError"
            )

        path = _resolve_path(filepath, OUTPUT_DIR)

        path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        characters_written = path.write_text(
            content,
            encoding="utf-8"
        )

        return {
            "success": True,
            "data": {
                "filepath": str(path),
                "characters_written": characters_written
            },
            "metadata": {
                "filename": path.name,
                "extension": path.suffix.lower()
            },
            "error": None
        }

    except Exception as e:
        return _error_response(str(e), type(e).__name__)


def search_in_file(filepath: str, keyword: str) -> dict:
    """
    Search for all non-overlapping occurrences of a keyword.

    Search is case-insensitive.
    """

    if not isinstance(keyword, str) or not keyword.strip():
        return _error_response(
            "Keyword cannot be empty.",
            "ValueError"
        )

    result = read_file(filepath)

    if not result["success"]:
        return result

    content = result["data"]["content"]

    matches = []
    context_window = 40

    for match in re.finditer(
        re.escape(keyword),
        content,
        flags=re.IGNORECASE
    ):
        start = max(0, match.start() - context_window)

        end = min(
            len(content),
            match.end() + context_window
        )

        matches.append({
            "match": match.group(),
            "position": match.start(),
            "context": content[start:end]
        })

    return {
        "success": True,
        "data": {
            "keyword": keyword,
            "total_matches": len(matches),
            "matches": matches
        },
        "metadata": result["metadata"],
        "error": None
    }

