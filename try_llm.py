
from resume_assistant.llm.llm_file_assistant import (
    request_tool_call,
)


message = request_tool_call(
    "List all PDF resumes inside the data/resumes directory."
)

print("MODEL RESPONSE:")
print(message)

print("\nCONTENT:")
print(message.content)

print("\nTOOL CALLS:")

if message.tool_calls:
    for tool_call in message.tool_calls:
        print("Tool:", tool_call.function.name)
        print("Arguments:", tool_call.function.arguments)
else:
    print("The model did not request a tool.")
