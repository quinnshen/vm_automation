# Demo Walkthrough

## What Problem This Demo Simulates

This demo simulates a lightweight automation flow that receives raw meeting notes and converts them into structured JSON that another system could act on.

## Input Example

```json
{
  "task_type": "meeting_summary",
  "source": "n8n_webhook",
  "input_text": "Team sync notes: Maya will prepare the client summary by 2026-04-12. Ken will review the draft before sending it to the client.",
  "metadata": {
    "channel": "webhook",
    "request_id": "demo-request-001"
  }
}
```

## Processing Path

1. A webhook request reaches n8n.
2. n8n forwards the request body to `helper_service`.
3. `helper_service` sends the text to the configured LLM path.
4. The structured result is validated and returned as JSON.
5. n8n responds to the original webhook caller.

## Output Example

```json
{
  "success": true,
  "run_id": "00000000-0000-0000-0000-000000000000",
  "structured_output": {
    "title": "Client Summary Draft",
    "summary": "The team agreed to prepare a client summary and review it before sending.",
    "action_items": [
      {
        "task": "Prepare client summary",
        "owner": "Maya",
        "deadline": "2026-04-12"
      },
      {
        "task": "Review the draft",
        "owner": "Ken",
        "deadline": ""
      }
    ]
  },
  "needs_review": false
}
```

## Why n8n + helper_service Is a Useful Split

- `n8n` is good at orchestration, triggers, and connecting systems
- `helper_service` is a better place for prompt design, provider configuration, validation, and future business logic
- This split keeps the workflow easy to understand while keeping AI-specific code in a normal application service

## What Would Be Added Next

- Notion integration
- Persistence for runs and outputs
- Deployment to a cloud VM
