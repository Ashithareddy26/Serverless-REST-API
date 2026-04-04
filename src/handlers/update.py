import json
import os
from pymongo import MongoClient
from models.item import ItemUpdate
from pydantic import ValidationError

client = MongoClient(os.environ['MONGO_URI'])
collection = client['itemsdb']['items']

def handler(event, context):
    item_id = event['pathParameters']['id']
    
    try:
        body = ItemUpdate(**json.loads(event['body']))
    except ValidationError as e:
        return {'statusCode': 422, 'body': e.json()}
    
    # Only update fields that were actually sent
    updates = {k: v for k, v in body.dict().items() if v is not None}
    result = collection.update_one({'_id': item_id}, {'$set': updates})
    
    if result.matched_count == 0:
        return {'statusCode': 404, 'body': json.dumps({'error': 'Item not found'})}
    
    return {'statusCode': 200, 'body': json.dumps({'message': 'Updated successfully'})}
