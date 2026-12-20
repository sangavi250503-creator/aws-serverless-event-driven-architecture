import json
import os
import uuid

import boto3

dynamodb = boto3.resource("dynamodb")
events = boto3.client("events")


def handler(event, context):

    try:
        body = json.loads(event.get("body") or "{}")

        task_name = body.get("task")

        if not isinstance(task_name, str) or not task_name.strip():
            return {
                "statusCode": 400,
                "body": json.dumps({
                    "message": "Task name is required"
                })
            }

        task_id = str(uuid.uuid4())

        table = dynamodb.Table(
            os.environ["TASKS_TABLE"]
        )

        table.put_item(
            Item={
                "taskId": task_id,
                "task": task_name.strip(),
                "status": "CREATED"
            }
        )

        response = events.put_events(
            Entries=[
                {
                    "Source": "task.application",
                    "DetailType": "TaskCreated",
                    "Detail": json.dumps({
                        "taskId": task_id,
                        "task": task_name.strip()
                    }),
                    "EventBusName": os.environ["EVENT_BUS_NAME"]
                }
            ]
        )

        if response.get("FailedEntryCount", 0) > 0:
            raise RuntimeError("Failed to publish task event")

        return {
            "statusCode": 201,
            "body": json.dumps({
                "message": "Task created successfully",
                "taskId": task_id
            })
        }

    except (ValueError, TypeError):
        return {
            "statusCode": 400,
            "body": json.dumps({
                "message": "Invalid JSON request"
            })
        }
