from openai import OpenAI


client = OpenAI(
    api_key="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",
)

completion = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {
            "role": "system",
            "content": "You are a virtual assistant named jarvis skilled in general tasks like Alexa and Google Cloud."
        },
        {
            "role": "user",
            "content": "What is coding."
        }
    ]
)

print(completion.choices[0].message.content)