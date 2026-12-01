
from resume_assistant.tools.fs_tools import (
    list_files,
    read_file,
    write_file,
    search_in_file,
)

from resume_assistant.llm.tool_schemas import (
    ListFilesInput,
    ReadFileInput,
    WriteFileInput,
    SearchInFileInput,
)


TOOL_REGISTRY = {
    "list_files": {
        "function": list_files,
        "input_model": ListFilesInput,
    },
    "read_file": {
        "function": read_file,
        "input_model": ReadFileInput,
    },
    "write_file": {
        "function": write_file,
        "input_model": WriteFileInput,
    },
    "search_in_file": {
        "function": search_in_file,
        "input_model": SearchInFileInput,
    },
}
