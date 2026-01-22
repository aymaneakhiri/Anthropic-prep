from dotenv import load_dotenv
import os
from anthropic import Anthropic

load_dotenv()  # Loads from .env file

client = Anthropic()  # Uses ANTHROPIC_API_KEY from .env

response = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=100,
    messages=[
        {"role": "user", "content": "Hi!"}
    ],
)

# Test document

transfer = """
Paris is the capital of France.
It's known for the Eiffel Tower.
Many people visit each year.
"""

response = client.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=100,
    messages=[
        {"role": "user", "content": f"Extract the main topic in 2 words:\n\n{transfer}"}
    ],
)

print(f"Summary: {response.content[0].text}")