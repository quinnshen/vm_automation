from app.schemas import AIProcessRequest


def build_prompt(payload: AIProcessRequest) -> str:
    return f"""You are extracting a structured meeting summary from the source text below.

Return JSON only.
Do not include markdown fences.
Do not include any explanation before or after the JSON.
Use this exact structure:
{{
  "title": "string",
  "summary": "string",
  "action_items": [
    {{
      "task": "string",
      "owner": "string",
      "deadline": "YYYY-MM-DD"
    }}
  ]
}}

Do not guess absolute calendar dates unless the source text provides enough information to determine them reliably.
If the source uses a relative date such as "next Friday", "tomorrow", or "in two weeks" and no reference date is provided, return an empty string for "deadline".
If a deadline is not explicitly stated or cannot be resolved confidently from the source text, return an empty string for "deadline".

Task type: {payload.task_type}
Source: {payload.source}

Meeting notes:
{payload.input_text}
"""
