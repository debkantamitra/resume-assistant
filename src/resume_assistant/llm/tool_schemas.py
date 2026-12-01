
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class ToolInput(BaseModel):
    """Base model shared by all tool inputs."""

    model_config = ConfigDict(extra="forbid")


class ListFilesInput(ToolInput):
    """List files in the permitted resumes directory."""
    
    directory: str = Field(
        description="Directory to list, usually data/resumes"
    )
    extension: Optional[str] = Field(
        default=None,
        description="Optional extension filter, such as .pdf or .txt"
    )


class ReadFileInput(ToolInput):
    """Read and extract text from a resume."""

    filepath: str = Field(
        description="Path to a PDF, TXT or DOCX resume"
    )


class WriteFileInput(ToolInput):
    """Write text content into the output directory."""

    filepath: str = Field(
        description="Output file path inside the output directory"
    )
    content: str = Field(
        description="Text content to write"
    )


class SearchInFileInput(ToolInput):
    """Search for a keyword in a resume."""
    
    filepath: str = Field(
        description="Path to the resume file"
    )
    keyword: str = Field(
        min_length=1,
        description="Keyword to search for"
    )