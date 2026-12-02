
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
        print("\n\nTool:", tool_call.function.name)
        print("\n\nArguments:", tool_call.function.arguments)
        print("\n\nTool Call ID:", tool_call.id)

else:
    print("The model did not request a tool.")
