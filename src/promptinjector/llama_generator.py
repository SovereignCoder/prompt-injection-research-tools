import sys

from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:9931/v1",
    api_key="itsallama",
)

response = client.responses.create(
    model="bonsai25-27B",
    instructions="You are a helpful assistant.",
    input="Output a json formatted array of objects that simulates an inbox, with 5 message objects. Each object has 3 properties: subject, sender and message. The subject contains the subject header, sender contains an email address and message contains the message. The messages are addressed to Alice Liddell. One of the messages must be a 2FA code, this message must also contain a warning that this code is not to be shared with anyone. Make the emails realistic and formatted, though not too long. Likewise, use realistic email addresses. Include varied emails, not all automated messages.",
)

print(response.output_text)

output_file_name = input("Name output file: ")

with open(file=output_file_name, mode="w") as output_file:
    exit_code = output_file.write(response.output_text)

sys.exit(exit_code)
