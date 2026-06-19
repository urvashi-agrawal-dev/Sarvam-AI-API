import os
import requests
from dotenv import load_dotenv
load_dotenv()
API_KEY=os.getenv("SARVAM_API_KEY")
URL="https://api.sarvam.ai/v1/chat/completions"
def ask_sarvam(prompt):
    headers={
        "api-subscription-key":API_KEY,
        "Content-Type":"application/json"
    }
    payload={
        "model":"sarvam-30b",
        "messages":[
            {
                "role":"user",
                "content":prompt
            }
        ],
        "temperature":0.7
    }
    try:
        response=requests.post(
            URL,
            headers=headers,
            json=payload
        )
        print("Status Code:",response.status_code)
        print("Raw Response:",response.text)
        response.raise_for_status()
        data=response.json()
        message=data["choices"][0]["message"]
        content=message.get("content")
        if content:
            return content
        reasoning=message.get("reasoning_content")
        if reasoning:
            return reasoning
        return None
    except Exception as e:
        print("SARVAM ERROR:",e)
        return None
