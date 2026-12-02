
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



def run_assistant(user_message: str, max_iterations: int = 5):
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

    for _ in range(max_iterations):
        response = client.chat.completions.create(
            model=OPENROUTER_MODEL,
            messages=messages,
            tools=tools,
            tool_choice="auto",
            max_tokens=1000,
        )

        assistant_message = response.choices[0].message

        if not assistant_message.tool_calls:
            return assistant_message.content

        messages.append(
            assistant_message.model_dump(exclude_none=True)
        )

        for tool_call in assistant_message.tool_calls:
            result = execute_tool(
                tool_call.function.name,
                tool_call.function.arguments,
            )

            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result),
            })

    return "Maximum iterations reached. Unable to complete the request."
