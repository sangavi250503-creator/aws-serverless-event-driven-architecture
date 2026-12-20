import json


def handler(event, context):

    for record in event.get("Records", []):

        message = json.loads(record["body"])

        event_type = message.get("detail-type")
        detail = message.get("detail", {})

        if event_type == "TaskCreated":

            task_id = detail.get("taskId")

            print(
                f"Processing TaskCreated event: {task_id}"
            )

    return {
        "statusCode": 200,
        "body": "Events processed successfully"
    }
