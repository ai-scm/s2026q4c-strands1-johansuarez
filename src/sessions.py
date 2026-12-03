import json
import os

import boto3
from botocore.exceptions import ClientError
from dotenv import load_dotenv


load_dotenv()


def get_dynamodb():
    return boto3.resource(
        "dynamodb",
        endpoint_url=os.environ["DYNAMODB_ENDPOINT_URL"],
        region_name=os.getenv(
            "DYNAMODB_REGION", "us-east-1"
        ),
        aws_access_key_id="local",
        aws_secret_access_key="local"
    )


def get_table():
    dynamodb = get_dynamodb()

    return dynamodb.Table(
        os.getenv("DYNAMODB_TABLE", "agent-sessions")
    )


def initialize_table():
    table = get_table()

    try:
        table.load()
        print(f"Table already exists: {table.name}")

    except ClientError as error:
        if (
            error.response["Error"]["Code"]
            != "ResourceNotFoundException"
        ):
            raise

        table = get_dynamodb().create_table(
            TableName=table.name,
            KeySchema=[
                {
                    "AttributeName": "sessionID",
                    "KeyType": "HASH"
                }
            ],
            AttributeDefinitions=[
                {
                    "AttributeName": "sessionID",
                    "AttributeType": "S"
                }
            ],
            BillingMode="PAY_PER_REQUEST"
        )

        table.wait_until_exists()

        print(f"Table created: {table.name}")


def get_session_history(session_id: str) -> list:
    table = get_table()

    response = table.get_item(
        Key={"sessionID": session_id},
        ConsistentRead=True
    )

    item = response.get("Item")

    if item is None:
        return []

    return json.loads(item["messages"])


def update_session_history(
    session_id: str,
    messages: list
):
    table = get_table()

    table.put_item(
        Item={
            "sessionID": session_id,
            "messages": json.dumps(
                messages,
                ensure_ascii=False
            )
        }
    )


if __name__ == "__main__":
    initialize_table()