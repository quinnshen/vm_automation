# Local Runbook

## Prerequisites

- Docker
- Docker Compose

## Startup

1. Copy `.env.example` to `.env`
2. Run `docker compose up --build`

## Mock Mode

- This step uses a mock LLM response by default
- No real LLM key is required for the first local smoke test
- `LLM_PROVIDER=mock` is the intended default for local verification
- `N8N_HOST=localhost` is correct for local development and should be changed later for cloud deployment

## DashScope Mode

1. Set `LLM_PROVIDER=dashscope` in `.env`
2. Set `DASHSCOPE_API_KEY` to your DashScope-compatible API key
3. Set `DASHSCOPE_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1`
4. Optionally change `DASHSCOPE_MODEL` from `qwen-max`
5. Rebuild and restart with `docker compose up -d --build`

## Smoke Tests

- `GET /health`
- `POST /api/ai/process`
- Mock mode is still recommended for basic local smoke tests because it removes external model dependencies

## First n8n Workflow

Build the first workflow manually in the n8n UI.

1. Open n8n and create a new workflow.
2. Add a `Webhook Trigger` node.
3. Set the webhook to accept `POST` requests.
4. Add an `HTTP Request` node after the webhook.
5. Set the `HTTP Request` method to `POST`.
6. Set the URL to `http://helper_service:8000/api/ai/process`.
7. Set the request body type to JSON.
8. Pass through a JSON body that matches the helper service request contract. You can start from `n8n/sample_payloads/request_ok.json`.
9. Add a `Respond to Webhook` node after the `HTTP Request` node.
10. Configure `Respond to Webhook` to return the JSON received from the helper service.

Inside Docker Compose, n8n must call the helper service with `http://helper_service:8000/api/ai/process`.
Do not use `http://localhost:8000/api/ai/process` inside the n8n container. Inside that container, `localhost` points back to n8n itself, not to the helper service.

## End-to-End Testing

### Helper Service Direct Test

```bash
curl http://localhost:8000/health
```

```bash
curl -X POST http://localhost:8000/api/ai/process \
  -H "Content-Type: application/json" \
  -d @n8n/sample_payloads/request_ok.json
```

### n8n Webhook Test

1. Open the workflow in n8n.
2. If you are using the Test URL, click `Execute workflow` or `Listen for test event` before sending the request.
3. Copy the webhook URL from n8n.
4. Run:

```bash
./scripts/test_n8n_webhook.sh "YOUR_N8N_WEBHOOK_URL"
```

The Test URL waits for a live test event from the editor session.
The Production URL behaves differently and is meant for an active saved workflow.

## Troubleshooting

- Confirm ports `5432`, `5678`, and `8000` are free
- Check `docker compose logs`
