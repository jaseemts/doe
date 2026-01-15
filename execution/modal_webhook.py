import modal
import json
import os

app = modal.App("claude-orchestrator")

# Define the image with necessary dependencies
image = modal.Image.debian_slim().pip_install("requests")

@app.function(image=image)
@modal.web_endpoint()
def directive(slug: str):
    """
    Executes a directive based on the provided slug.
    """
    with open("execution/webhooks.json", "r") as f:
        webhooks = json.load(f)
    
    if slug not in webhooks:
        return {"error": f"Webhook slug '{slug}' not found."}, 404
    
    directive_path = webhooks[slug]
    return {"status": "success", "message": f"Executing directive: {directive_path}"}

@app.function(image=image)
@modal.web_endpoint()
def list_webhooks():
    """
    Lists all registered webhooks.
    """
    with open("execution/webhooks.json", "r") as f:
        webhooks = json.load(f)
    return webhooks
