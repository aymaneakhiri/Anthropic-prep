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

git add 01_document_summarizer.py
git commit -m "01_document_summarizer: working summarizer using Claude API"
git push