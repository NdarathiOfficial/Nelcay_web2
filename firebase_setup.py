import firebase_admin
from firebase_admin import credentials, firestore
import os
import json

# This only runs once when the server starts
if not firebase_admin._apps:
    creds_env = os.environ.get('FIREBASE_CREDENTIALS')

    if creds_env:
        # Load from environment variable (Vercel)
        cred_dict = json.loads(creds_env)
        cred = credentials.Certificate(cred_dict)
    else:
        # Load from local file (Local development)
        cred = credentials.Certificate("Nelcay/serviceAccountKey.json")

    firebase_admin.initialize_app(cred)

db = firestore.client()