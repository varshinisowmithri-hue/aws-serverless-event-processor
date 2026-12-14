
import json
from datetime import datetime, timezone

def lambda_handler(event, context):
    name = event.get("name", "Varshini")
    task = event.get("task", "Cloud Event Processing")

    response = {
        "status": "success",
        "message": f"Hello, {name}!",
        "task": task,
        "processed_at": datetime.now(timezone.utc).isoformat(),
        "service": "AWS Lambda"
    }

    return {
        "statusCode": 200,
        "body": json.dumps(response)
    }
