import json
import boto3
import uuid

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ExpensesTable')

CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "POST,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type"
}

def lambda_handler(event, context):

    # ✅ CORS preflight
    if event["httpMethod"] == "OPTIONS":
        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": ""
        }

    try:
        body = json.loads(event.get("body", "{}"))

        if "amount" not in body:
            return {
                "statusCode": 400,
                "headers": CORS_HEADERS,
                "body": json.dumps("amount is required")
            }

        expense_id = str(uuid.uuid4())

        table.put_item(Item={
            "expense_id": expense_id,
            "amount": int(body["amount"]),
            "category": body.get("category", "General"),
            "description": body.get("description", "")
        })

        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": json.dumps({
                "message": "Expense created",
                "expense_id": expense_id
            })
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps(str(e))
        }
