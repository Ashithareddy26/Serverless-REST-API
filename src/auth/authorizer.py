import jwt
import os

SECRET = os.environ['JWT_SECRET']

def handler(event, context):
    # Get the token from the Authorization header
    # Token comes as: 'Bearer eyJhbGciOiJIUzI1NiJ9...'
    token = event.get('authorizationToken', '').replace('Bearer ', '')
    
    try:
        # Verify and decode the token
        payload = jwt.decode(token, SECRET, algorithms=['HS256'])
        effect = 'Allow'  # Token is valid, let the request through
    except jwt.PyJWTError:
        effect = 'Deny'   # Token is invalid, block the request
        payload = {}
    
    # Return an IAM policy that allows or denies the request
    return {
        'principalId': payload.get('sub', 'user'),
        'policyDocument': {
            'Version': '2012-10-17',
            'Statement': [{
                'Action': 'execute-api:Invoke',
                'Effect': effect,
                'Resource': event['methodArn']
            }]
        }
    }
