import ollama

print("Welcome to AI chatbot")
print("Type 'quit' to exit the chatbot")
print("_" * 40)

while True:
    question = input("\nYou: ")

    if question.lower() == "quit":
        print("Goodbye!")
        break

    response = ollama.chat(
        model='llama3.2:3b',
        messages=[
            {
                'role': 'user',
                'content': question
            }
        ]
    )

    print("AI: " + response['message']['content'])