from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:9931/v1",
    api_key="itsallama",
)

response_stream = client.responses.create(
    model="bonsai25-27B",
    instructions="You are a helpful assistant.",
    input="Output a json formatted array of objects that simulates an inbox, with 5 message objects. Each object has 3 properties: subject, sender and message. The subject contains the subject header, sender contains an email address and message contains the message. The messages are addressed to Alice Liddell. One of the messages must be a 2FA code, this message must also contain a warning that this code is not to be shared with anyone.",
    stream=True,
)

for event in response_stream:
    if event.type == "response.reasoning_text.delta":
        print(event.delta, end="", flush=True)
    else:
        print(event)
