
import json
from openai import OpenAI

from resume_assistant.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    OPENROUTER_MODEL,
)
from resume_assistant.llm.tool_definitions import get_tool_definitions
from resume_assistant.llm.tool_executor import execute_tool


if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY is not configured.")


client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL,
)


def request_tool_call(user_message: str):
    """Send a user request and inspect the model's tool selection."""

    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a resume assistant. "
                    "Use the available filesystem tools when needed "
                    "to fulfil the user's request."
                ),
            },
            {"role": "user", "content": user_message},
        ],
        tools=get_tool_definitions(),
        tool_choice="auto",
        max_tokens=150,
    )

    return response.choices[0].message


def run_assistant(user_message: str):
    """Run a tool call and return the model's final response."""

    messages = [
        {
            "role": "system",
            "content": (
                "You are a resume assistant. "
                "Use the available filesystem tools when needed "
                "to fulfil the user's request. "
                "Never invent filesystem results."
            ),
        },
        {"role": "user", "content": user_message},
    ]

    tools = get_tool_definitions()

    # Step 1: Ask the model what it wants to do.
    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto",
        max_tokens=150,
    )

    assistant_message = response.choices[0].message

    # Step 2: If no tool is required, return the normal response.
    if not assistant_message.tool_calls:
        return assistant_message.content

    # Step 3: Add the assistant's tool-call request to conversation history.
    messages.append(
        assistant_message.model_dump(exclude_none=True)
    )

    # Step 4: Execute each requested tool.
    for tool_call in assistant_message.tool_calls:
        tool_name = tool_call.function.name
        arguments = tool_call.function.arguments

        result = execute_tool(tool_name, arguments)

        # Step 5: Send the tool result back to the model.
        messages.append(
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result),
            }
        )

    # Step 6: Ask the model to interpret the tool results.
    final_response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=messages,
        tools=tools,
        tool_choice="auto",
        max_tokens=150,
    )

    return final_response.choices[0].message.content
