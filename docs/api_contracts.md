# API Contracts

## Helper Service

### `GET /health`

Returns service liveness status.

### `POST /api/ai/process`

This endpoint is the first helper service integration point for n8n.
The n8n `HTTP Request` node should forward the incoming webhook request body to this path and pass the JSON response forward to `Respond to Webhook`.

Request body:

```json
{
  "task_type": "meeting_summary",
  "source": "n8n_webhook",
  "input_text": "Meeting notes go here.",
  "metadata": {
    "channel": "webhook",
    "request_id": "optional-string"
  }
}
```

Request fields:

- `task_type`: string, required
- `source`: string, required
- `input_text`: string, required
- `metadata`: object, optional

Response body:

```json
{
  "success": true,
  "run_id": "00000000-0000-0000-0000-000000000000",
  "structured_output": {
    "title": "string",
    "summary": "string",
    "action_items": [
      {
        "task": "string",
        "owner": "string",
        "deadline": "YYYY-MM-DD"
      }
    ]
  },
  "needs_review": false
}
```

Response fields:

- `success`: boolean
- `run_id`: UUID string
- `structured_output.title`: string
- `structured_output.summary`: string
- `structured_output.action_items`: array
- `structured_output.action_items[].task`: string
- `structured_output.action_items[].owner`: string
- `structured_output.action_items[].deadline`: string, either `YYYY-MM-DD` or an empty string when no reliable absolute date is available
- `needs_review`: boolean

Container-to-container URL for n8n inside Docker Compose:

- `http://helper_service:8000/api/ai/process`

## Notes

- The JSON body received by the n8n webhook should be forwarded to the helper service without changing the schema
- Do not use `localhost` for the helper service URL from inside the n8n container
- Request and response shapes should stay aligned with `helper_service/app/schemas.py`
- Contracts are expected to evolve as workflow logic is added
