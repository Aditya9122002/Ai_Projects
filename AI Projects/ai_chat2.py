import ollama

question = input("ask Any question: ")

response = ollama.chat(
    model = 'llama3.2:3b',
    messages = [
        {
            'role': 'user',
            'content': question
        }
    ]
)
print(response['message']['content'])