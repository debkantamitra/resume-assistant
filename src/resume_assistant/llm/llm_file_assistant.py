
from openai import OpenAI

from resume_assistant.config import (
    OPENROUTER_API_KEY,
    OPENROUTER_BASE_URL,
    OPENROUTER_MODEL,
)

from resume_assistant.llm.tool_definitions import (
    get_tool_definitions,
)


if not OPENROUTER_API_KEY:
    raise ValueError("OPENROUTER_API_KEY is not configured.")


client = OpenAI(
    api_key=OPENROUTER_API_KEY,
    base_url=OPENROUTER_BASE_URL
)


def request_tool_call(user_message: str):
    """Send a user request and inspect the model's tool selection."""

    tools = get_tool_definitions()

    response = client.chat.completions.create(
        model=OPENROUTER_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a resume assistant. "
                    "Use the available filesystem tools when needed "
                    "to fulfil the user's request."
                )
            },
            {
                "role": "user",
                "content": user_message
            }
        ],
        tools=tools,
        tool_choice="auto",
        max_tokens=150,
    )

    return response.choices[0].message
