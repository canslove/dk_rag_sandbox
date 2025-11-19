import warnings
warnings.filterwarnings("ignore", category=DeprecationWarning)

import os, sys
from dotenv import load_dotenv
load_dotenv()

from ollama import Client
client = Client(
    host="https://ollama.com",
    headers={'Authorization': 'Bearer ' + os.environ.get('OLLAMA_API_KEY')}
)

messages = [
    {"role": "user", 
     "content": "Why is the sky blue?",
    },
]

for part in client.chat('gpt-oss:120b-cloud', messages=messages, stream=True):
    print(part['message']['content'], end='', flush=True)