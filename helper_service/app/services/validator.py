import json

from app.schemas import ActionItem, StructuredOutput


def validate_model_output(raw_text: str) -> StructuredOutput:
    try:
        data = json.loads(raw_text)
    except json.JSONDecodeError as exc:
        raise ValueError("Model output is not valid JSON.") from exc

    if not isinstance(data, dict):
        raise ValueError("Model output must be a JSON object.")

    required_keys = {"title", "summary", "action_items"}
    missing_keys = required_keys - set(data.keys())
    if missing_keys:
        raise ValueError(
            f"Model output is missing required keys: {', '.join(sorted(missing_keys))}."
        )

    action_items = data["action_items"]
    if not isinstance(action_items, list):
        raise ValueError("Model output field 'action_items' must be a list.")

    validated_items: list[ActionItem] = []
    for index, item in enumerate(action_items):
        if not isinstance(item, dict):
            raise ValueError(f"Action item at index {index} must be an object.")

        item_required_keys = {"task", "owner", "deadline"}
        missing_item_keys = item_required_keys - set(item.keys())
        if missing_item_keys:
            raise ValueError(
                "Action item at index "
                f"{index} is missing required keys: {', '.join(sorted(missing_item_keys))}."
            )

        validated_items.append(
            ActionItem(
                task=str(item["task"]),
                owner=str(item["owner"]),
                deadline=str(item["deadline"]),
            )
        )

    return StructuredOutput(
        title=str(data["title"]),
        summary=str(data["summary"]),
        action_items=validated_items,
    )
