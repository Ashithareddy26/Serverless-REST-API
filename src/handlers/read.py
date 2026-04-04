import json
import os
from pymongo import MongoClient

client = MongoClient(os.environ['MONGO_URI'])
collection = client['itemsdb']['items']

def handler(event, context):
    # Get the item ID from the URL (e.g., /items/abc-123)
    item_id = event['pathParameters']['id']
    
    item = collection.find_one({'_id': item_id})
    if not item:
        return {'statusCode': 404, 'body': json.dumps({'error': 'Item not found'})}
    
    item['id'] = item.pop('_id')
    return {'statusCode': 200, 'body': json.dumps(item)}
