import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('ExpensesTable')

CORS_HEADERS = {
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "DELETE,OPTIONS",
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
        expense_id = event["queryStringParameters"]["expense_id"]

        table.delete_item(Key={"expense_id": expense_id})

        return {
            "statusCode": 200,
            "headers": CORS_HEADERS,
            "body": json.dumps("Expense deleted")
        }

    except Exception as e:
        return {
            "statusCode": 500,
            "headers": CORS_HEADERS,
            "body": json.dumps(str(e))
        }
