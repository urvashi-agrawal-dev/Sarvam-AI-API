
#building a chatbot using sarvamai api
from sarvamai import SarvamAI
client=SarvamAI(
    api_subscription_key="sk_0e57iu4t_babo9oTPEz0ywLb4T9p66aVL"
)
while True:
    user=input("You: ")
    response=client.chat.completions(
        model="sarvam-30b",
        messages=[
            {
                "role":"user",
                "content":user
            }
        ]
    )
    print("Bot:",response.choices[0].message.content)


    