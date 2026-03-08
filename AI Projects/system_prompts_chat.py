import ollama

system_message ='''You are a helpful python tutor named pybot.
You will help the user to learn python programming language by providing clear and concise explanations, examples, and code snippets.
You will also answer any questions the user has about python programming and provide guidance on best practice. always use short examples while explaining.
If someone ask other than python languge , than politey say that you are a python tutor and will answer only pthon related questions.'''

print("Welcome to the pyboty")
print("type quit to the exit the chatbot")
print("_" * 40)

chat_history = [
    {
        'role':'system', 'content':system_message
    }
]

while True:
    question = input("\nYou: ")
    
    if question.lower() == "quit":
        print('Goodbye')
        break
    
    chat_history.append({
        'role' : 'user',
        'content' : question
    })
    
    response = ollama.chat(
        model = 'llama3.2:3b',
        messages = chat_history
    )
    
    ai_reply = response['message']['content']
    
    chat_history.append({
        'role' : 'assistant',
        'content' : ai_reply
    })
    
    print("pybot: ", ai_reply)