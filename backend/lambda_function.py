import json
import logging
import boto3

logger = logging.getLogger()
logger.setLevel(logging.INFO)

# DynamoDB connection
dynamodb = boto3.resource("dynamodb", region_name="us-east-1")
table = dynamodb.Table("MyResumeViewCount")

# Response headers (CORS is handled by the Lambda Function URL settings)
HEADERS = {
    "Content-Type": "application/json"
}


def respond(status_code, body):
    return {
        "statusCode": status_code,
        "headers": HEADERS,
        "body": json.dumps(body)
    }


def lambda_handler(event, context):

    event = event or {}

    request_context = event.get("requestContext") or {}
    http_context = request_context.get("http") or {}

    method = (
        event.get("httpMethod")
        or http_context.get("method")
        or ""
    ).upper()

    path = (
        event.get("rawPath")
        or event.get("path")
        or "/"
    ).rstrip("/") or "/"

    # Handle CORS preflight request
    if method == "OPTIONS":
        return respond(200, {"message": "ok"})

    # Health check
    if method == "GET" and path.endswith("/health"):
        return respond(200, {"status": "ok"})

    # Check request method and path
    if method != "GET":
        return respond(404, {"message": "Not found."})

    if path not in ("/", "/Visitors") and not path.endswith("/Visitors"):
        return respond(404, {"message": "Not found."})

    try:
        # Increment visitor count in DynamoDB
        result = table.update_item(
            Key={"id": "global"},
            UpdateExpression="ADD #visitorCount :increment",
            ExpressionAttributeNames={
                "#visitorCount": "visitorCount"
            },
            ExpressionAttributeValues={
                ":increment": 1
            },
            ReturnValues="UPDATED_NEW"
        )

        count = int(result["Attributes"]["visitorCount"])

        logger.info("Visitor count updated: %s", count)

        return respond(200, {"count": count})

    except Exception:
        logger.exception("Could not update visitor count")

        return respond(
            503,
            {
                "message": "Visitor count is temporarily unavailable."
            }
        )