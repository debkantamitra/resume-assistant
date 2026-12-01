
import json

from pydantic import ValidationError

from resume_assistant.llm.tool_registry import TOOL_REGISTRY


def execute_tool(tool_name: str, arguments: str) -> dict:
    """Validate and execute a registered tool."""

    tool = TOOL_REGISTRY.get(tool_name)

    if tool is None:
        return {
            "success": False,
            "error": f"Unknown tool: {tool_name}",
        }

    try:
        parsed_arguments = json.loads(arguments)

        validated_input = tool["input_model"].model_validate(
            parsed_arguments
        )

        result = tool["function"](
            **validated_input.model_dump()
        )

        return {
            "success": True,
            "result": result,
        }

    except json.JSONDecodeError:
        return {
            "success": False,
            "error": "Invalid JSON arguments.",
        }

    except ValidationError as e:
        return {
            "success": False,
            "error": "Tool argument validation failed.",
            "details": e.errors(),
        }

    except Exception as e:
        return {
            "success": False,
            "error": str(e),
        }
