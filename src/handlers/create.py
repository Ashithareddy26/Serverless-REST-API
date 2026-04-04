import json
import uuid
import os
from pymongo import MongoClient
from models.item import ItemCreate
from pydantic import ValidationError

# This creates a connection to MongoDB.
# It stays alive between Lambda calls for better performance.
client = MongoClient(os.environ['MONGO_URI'])
collection = client['itemsdb']['items']

def handler(event, context):
    try:
        # Parse and validate the request body
        body = ItemCreate(**json.loads(event['body']))
    except ValidationError as e:
        return {'statusCode': 422, 'body': e.json()}
    
    # Create a new item with a unique ID
    item = {'_id': str(uuid.uuid4()), **body.dict()}
    collection.insert_one(item)
    
    # Rename _id to id for the response
    item['id'] = item.pop('_id')
    return {'statusCode': 201, 'body': json.dumps(item)}