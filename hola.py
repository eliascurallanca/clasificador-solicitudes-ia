from dotenv import load_dotenv
from anthropic import Anthropic
load_dotenv()
client = Anthropic()
message = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=300,
    messages=[
        {
            "role": "user",
            "content": "Explica en 2 frases qué es un webhook"
        }
    ]
)
for block in message.content:
    if block.type == "text":
        print(block.text)

print(
    "Uso de tokens:",
    f"entrada={message.usage.input_tokens},",
    f"salida={message.usage.output_tokens}",
)