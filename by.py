import os
import requests

API_KEY = os.getenv("SARVAM_API_KEY")
print("API KEY FOUND:",API_KEY is not None)
url = "https://api.sarvam.ai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

conversation = [
    {
        "role": "system",
        "content": "You are a helpful AI assistant."
    }
]

print("Sarvam Chatbot Started!")
print("Type 'exit' or 'quit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() in ["exit", "quit"]:
        print("Goodbye!")
        break

    conversation.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    payload = {
        "model": "sarvam-30b",
        "messages": conversation
    }

    try:
        response = requests.post(
            url,
            headers=headers,
            json=payload
        )
        print("Status:",response.status_code)
        data=response.json()
        if "error" in data:
            print("API Error:")
            print(data["error"])
            continue
        assistant_reply = data["choices"][0]["message"]["content"]

        print("\nAssistant:")
        print(assistant_reply)

        conversation.append(
            {
                "role": "assistant",
                "content": assistant_reply
            }
        )

    except Exception as e:
        print("Error:", e)