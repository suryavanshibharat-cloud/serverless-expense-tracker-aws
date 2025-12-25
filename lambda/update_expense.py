import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ExpensesTable')

CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "PUT,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type"
}

def lambda_handler(event, context):

    if event["httpMethod"] == "OPTIONS":
        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": ""
        }

    try:
        body = json.loads(event["body"])

        table.update_item(
            Key={"expense_id": body["expense_id"]},
            UpdateExpression="SET amount=:a, category=:c, description=:d",
            ExpressionAttributeValues={
                ":a": int(body["amount"]),
                ":c": body["category"],
                ":d": body["description"]
            }
        )

        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": json.dumps("Expense updated")
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps(str(e))
        }
