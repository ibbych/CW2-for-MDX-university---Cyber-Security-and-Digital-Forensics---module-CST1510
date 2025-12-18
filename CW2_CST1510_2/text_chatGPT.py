


from openai import OpenAI
client = OpenAI

prompt = "Hello, how are you?"

completion = client.chat.completions.create(
    model="gpt-5.2",
    messages=[
        {"role": "user", "content": prompt}
    ]
)


print(completion.chocices[0].message.content)