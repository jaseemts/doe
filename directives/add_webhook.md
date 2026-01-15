# Directive: Add Webhook

## Goal

Add a new event-driven execution endpoint using Modal.

## Inputs

- `name`: Name of the webhook
- `slug`: URL slug for the webhook
- `directive_file`: The markdown file in `directives/` that this webhook will execute

## Tools

- `execution/modal_webhook.py`
- `execution/webhooks.json`

## Steps

1. Create the directive file in `directives/` if it doesn't exist.
2. Add an entry to `execution/webhooks.json` mapping the slug to the directive file.
3. Deploy the webhook: `modal deploy execution/modal_webhook.py`.
4. Test the endpoint: `https://nick-90891--claude-orchestrator-directive.modal.run?slug={slug}`.

## Examples

- Slug `daily-report` -> `directives/generate_daily_report.md`
