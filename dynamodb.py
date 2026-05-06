#----------------------------------------- DynamoDB CREATE A TABLE --------------------------------------------------------------------------------------
# DynamoDB is a NoSQL database service in AWS. it stores data in tables.
import boto3

# Create DynamoDB client
dynamodb = boto3.client('dynamodb')

# Create a table
response = dynamodb.create_table(
    TableName='MyTable',

    # Define primary key
    KeySchema=[
        {
            'AttributeName': 'ID',
            'KeyType': 'HASH'   # Partition key
        }
    ],

    # Define attribute types
    AttributeDefinitions=[
        {
            'AttributeName': 'ID',
            'AttributeType': 'S'   # String type
        }
    ],

    # Provisioned capacity
    ProvisionedThroughput={
        'ReadCapacityUnits': 5,
        'WriteCapacityUnits': 5
    }
)

print("Table creation initiated.")
print(response)
