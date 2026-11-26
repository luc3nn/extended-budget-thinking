from openai import OpenAI
import os

client = OpenAI(base_url="https://sableapi.com/v1", api_key=os.environ["SABLE_API_KEY"])
 
stream = client.chat.completions.create(
    model="deepseek-v4.1-flash-1017-uncensored",
    stream=True,
    messages=[
        {"role": "user", "content": "hi"}
    ],
)
for chunk in stream:
    print(chunk.choices[0].delta.content or "", end="")
