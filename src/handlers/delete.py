import json
import os
from pymongo import MongoClient

client = MongoClient(os.environ['MONGO_URI'])
collection = client['itemsdb']['items']

def handler(event, context):
    item_id = event['pathParameters']['id']
    result = collection.delete_one({'_id': item_id})
    
    if result.deleted_count == 0:
        return {'statusCode': 404, 'body': json.dumps({'error': 'Item not found'})}
    
    return {'statusCode': 200, 'body': json.dumps({'message': 'Deleted successfully'})}
