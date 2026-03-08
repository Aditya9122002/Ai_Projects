import ollama

response = ollama.chat(
    model = 'llama3.2:3b',
    messages = [
        {'role': 'user', 'content': 'How much is the total population of the country india ?'}
    ]
)

print(response['message']['content'])