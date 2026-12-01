
from resume_assistant.llm.tool_registry import TOOL_REGISTRY


def get_tool_definitions() -> list:
    """Generate OpenAI-compatible tool definitions."""

    definitions = []

    for tool_name, tool_config in TOOL_REGISTRY.items():
        input_model = tool_config["input_model"]

        definitions.append({
            "type": "function",
            "function": {
                "name": tool_name,
                "description": (
                    input_model.__doc__
                    or f"Execute the {tool_name} tool."
                ),
                "parameters": input_model.model_json_schema(),
            }
        })

    return definitions
