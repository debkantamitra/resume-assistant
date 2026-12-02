
# LLM File System Assistant

An LLM File System Assistant that uses LLM function calling
to perform filesystem operations and analyze resume documents
through natural language queries.

The project demonstrates structured tool interfaces, document
processing, input validation, and multi-step LLM tool execution.

## Features

- Read and extract text from PDF, TXT, and DOCX resumes.
- List resume files with optional extension filtering.
- Retrieve file metadata, including size and modification date.
- Perform case-insensitive keyword searches with surrounding context.
- Generate and save resume summaries.
- Validate tool arguments using Pydantic.
- Support multi-step LLM tool calling.
- Restrict filesystem operations to permitted directories.
- Provide an interactive command-line interface.

## Tech Stack

- Python 3.9+
- OpenRouter API
- OpenAI Python SDK
- Pydantic
- PyPDF
- python-docx
- python-dotenv

## Project Structure

    resume-assistant/
    ├── src/
    │   └── resume_assistant/
    │       ├── __init__.py
    │       ├── config.py
    │       ├── tools/
    │       │   ├── __init__.py
    │       │   └── fs_tools.py
    │       └── llm/
    │           ├── __init__.py
    │           ├── llm_file_assistant.py
    │           ├── tool_schemas.py
    │           ├── tool_registry.py
    │           ├── tool_definitions.py
    │           └── tool_executor.py
    ├── data/
    │   └── resumes/
    ├── output/
    ├── main.py
    ├── .env.example
    ├── .gitignore
    ├── requirements.txt
    └── README.md

## Setup Instructions

### 1. Clone the repository

    git clone <repository-url>
    cd resume-assistant

### 2. Create a virtual environment

    python3 -m venv .venv
    source .venv/bin/activate

### 3. Install dependencies

    pip install -r requirements.txt

### 4. Configure environment variables

Create a .env file using the provided example:

    cp .env.example .env

Add your OpenRouter API key and preferred model:

    OPENROUTER_API_KEY=your_api_key
    OPENROUTER_MODEL=openai/gpt-4.1-mini

An API key can be obtained from https://openrouter.ai/keys.

Do not commit the .env file or expose your API key.

### 5. Run the application

    PYTHONPATH=src python main.py

## Example Queries

Once the application is running, enter queries such as:

- Read all resumes in the resumes folder.
- Find resumes mentioning Python experience.
- List all PDF resumes.
- Find candidates with Java experience.
- Create a summary file for resume_john_doe.pdf.
- Compare the technical skills of all candidates.

Type `exit` or `quit` to stop the application.

## Available Tools

| Tool | Description |
| --- | --- |
| read_file | Extracts text and metadata from PDF, TXT and DOCX files. |
| list_files | Lists files with metadata and optional extension filtering. |
| write_file | Writes content to a file and creates directories when needed. |
| search_in_file | Performs case-insensitive keyword searches with surrounding context. |

## Architecture

    User Query
        |
        v
    Interactive CLI
        |
        v
    LLM File Assistant
        |
        v
    OpenRouter LLM
        |
        v
    Tool Call Request
        |
        v
    Tool Executor
        |
        v
    Pydantic Validation
        |
        v
    Filesystem Tools
        |
        v
    Tool Execution Result
        |
        v
    LLM File Assistant
        |
        v
    Final Response

The application exposes filesystem tools to the LLM using
JSON schemas generated from Pydantic models.

When the LLM requests a tool, the application validates its
arguments, executes the corresponding Python function, and
returns the result to the model.

The process repeats until the LLM generates a final response
or reaches the configured maximum of five iterations.

## Design Decisions

### Structured Tool Interfaces

Pydantic models serve as a single source of truth for tool
input validation and JSON schema generation.

### Tool Registry

A centralized registry maps tool names to their corresponding
Python functions and input validation models.

### Multi-Step Tool Calling

The assistant supports multiple rounds of tool execution,
allowing it to discover, read, search, and summarize resumes
within a single user request.

### Filesystem Security

Read and search operations are restricted to the resumes
directory. Write operations are restricted to the output
directory to reduce unintended filesystem access.

### Error Handling

Tool execution errors are returned as structured responses,
allowing independent tool operations to continue when one
operation fails.

### Iteration Limit

A maximum of five LLM iterations per user request prevents
unbounded tool-calling loops.

## Sample Data

Sample resumes are stored in:

    data/resumes/

Generated summaries and other output files are stored in:

    output/

## Known Limitations

- Scanned PDFs requiring OCR are not supported.
- Conversation history is not maintained across user queries.
- Tool execution is sequential rather than concurrent.
- Complex requests may exceed the five-iteration limit.
- Tools executed during the final iteration may not receive
  further LLM interpretation.

## Learning Objectives

This project demonstrates:

- LLM function calling and tool use.
- Structured tool interface implementation.
- Programmatic filesystem operations.
- Document parsing and validation.
- Multi-step LLM orchestration.
- Error handling and filesystem security.
