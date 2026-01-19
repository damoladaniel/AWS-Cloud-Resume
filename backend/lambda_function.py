import boto3
import json

db = boto3.resource('dynamodb')
table = db.Table('ResumeCounter')

def lambda_handler(event, context):
    # Atomic increment
    res = table.update_item(
        Key={'ID': '1'},
        UpdateExpression='ADD visitor_count :inc',
        ExpressionAttributeValues={':inc': 1},
        ReturnValues="UPDATED_NEW"
    )
    return {
        'statusCode': 200,
        'headers': {'Access-Control-Allow-Origin': '*'},
        'body': json.dumps({'count': int(res['Attributes']['visitor_count'])})
    }