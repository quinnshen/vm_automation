# ai_automation_demo

## Project Overview

`ai_automation_demo` is a small local demo package for an AI-powered workflow built with n8n and a FastAPI helper service.
It is designed to be easy to run, easy to explain, and easy to extend in later steps.

## Demo Architecture

Current demo flow:

`Webhook -> n8n -> helper_service -> LLM -> structured JSON response`

Components:

- `n8n` receives webhook input and orchestrates the flow
- `helper_service` validates input and handles LLM interaction
- `LLM` runs in either mock mode or DashScope/Qwen mode
- `Postgres` is present in the local stack for future persistence work

## What the Current Demo Does

- Accepts a webhook payload shaped like a meeting-summary extraction request
- Forwards that payload from n8n to the helper service
- Processes the input through mock mode or DashScope mode
- Returns structured JSON with `title`, `summary`, and `action_items`

The current workflow is intentionally small and focused on proving the orchestration path works end to end.

## Tech Stack

- `Docker Compose`
- `n8n`
- `FastAPI`
- `Pydantic`
- `Python 3.11`
- `DashScope / Qwen` via OpenAI-compatible SDK
- `Postgres 16`

## Repository Structure

- `docs/`: runbook, API contracts, architecture notes, and demo walkthrough
- `helper_service/`: FastAPI app, services, routes, and container build files
- `n8n/sample_payloads/`: JSON payloads for local tests
- `n8n/workflows/`: exported workflow files and workflow notes
- `scripts/`: small curl-based test helpers

## How to Run Locally

1. Copy the env template:

```bash
cp .env.example .env
```

2. For the default demo path, keep `LLM_PROVIDER=mock` in `.env`.

3. Start the stack:

```bash
docker compose up -d --build
```

4. Open the services:

- Helper service: `http://localhost:8000`
- n8n: `http://localhost:5678`

## How to Test the Helper Service Directly

Health check:

```bash
curl http://localhost:8000/health
```

AI processing:

```bash
curl -X POST http://localhost:8000/api/ai/process \
  -H "Content-Type: application/json" \
  -d @n8n/sample_payloads/request_ok.json
```

## How to Test the n8n Workflow

1. Open n8n and load or recreate the workflow:
   `Webhook Trigger -> HTTP Request -> Respond to Webhook`
2. In the `HTTP Request` node, call:
   `http://helper_service:8000/api/ai/process`
3. Make sure the incoming webhook JSON body is forwarded dynamically to the helper service.
4. For the n8n Test URL, click `Execute workflow` or `Listen for test event` before sending the curl request.
5. Send a request to the webhook URL:

```bash
./scripts/test_n8n_webhook.sh "YOUR_N8N_WEBHOOK_URL"
```

The Test URL is for interactive testing in the editor.
The Production URL behaves differently and is intended for active workflows.

## Mock Mode vs DashScope Mode

Mock mode:

- Recommended for local smoke tests
- No external LLM dependency
- Returns the fixed mock structured response

DashScope mode:

- Uses a real Qwen model through DashScope
- Requires `DASHSCOPE_API_KEY`
- Requires `DASHSCOPE_BASE_URL=https://dashscope-intl.aliyuncs.com/compatible-mode/v1`
- Returns validated structured JSON from the live model

## Current Limitations

- No Notion integration yet
- No database write logic yet
- The first workflow is still managed manually in the n8n UI

## Next Planned Step

The next step is to add the next integration layer such as persistence, Notion sync, or cloud deployment.
