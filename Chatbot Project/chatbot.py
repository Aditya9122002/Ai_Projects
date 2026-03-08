import ollama
import datetime
import os

AI_NAME = "Jarvis"
USER_NAME = "Mark"
MODEL = 'llama3.2:3b'
SYSTEM_PROMPT = f"""You are {AI_NAME}, a smart and friendly personal AI assistant.
You are helpful, professional and slightly witty.
You remember everything said in the conversation.
You address the user as {USER_NAME}.
You keep answers clear and concise.
If you don't know something, you honestly say so."""

# ----------------------
# Functions
# ----------------------

def print_welcome():
    """Prints welcome screen"""
    os.system('cls')
    print("=" * 50)
    print(f"   🤖 Welcome to {AI_NAME} - Personal AI Assistant")
    print("=" * 50)
    print(f"   Model  : {MODEL}")
    print(f"   User   : {USER_NAME}")
    print("=" * 50)
    print("   Commands:")
    print("   /help  → Show commands")
    print("   /clear → Clear screen")
    print("   /save  → Save chat to file")
    print("   /quit  → Exit chatbot")
    print("=" * 50)
    print()

# ✅ print_help is NOW outside print_welcome!
def print_help():
    """Prints available commands"""
    print("\n📋 Available Commands:")
    print("  /help  → Show this help message")
    print("  /clear → Clear the screen")
    print("  /save  → Save conversation to file")
    print("  /quit  → Exit the chatbot")
    print()

def save_chat(chat_history):
    """Saves chat history to a text file"""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"chat_{timestamp}.txt"
    filepath = os.path.join("D:\\Python Models\\Chatbot Project", filename)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(f"Chat saved on: {datetime.datetime.now()}\n")
        f.write(f"AI: {AI_NAME} | Model: {MODEL}\n")
        f.write("=" * 50 + "\n\n")

        for message in chat_history:
            if message['role'] == 'user':
                f.write(f"You: {message['content']}\n\n")
            elif message['role'] == 'assistant':
                f.write(f"{AI_NAME}: {message['content']}\n\n")

    print(f"\n✅ Chat saved to: {filename}")

def chat(chat_history, question):
    """Sends message to AI and returns response"""
    chat_history.append({
        'role': 'user',
        'content': question
    })

    response = ollama.chat(
        model=MODEL,
        messages=chat_history
    )

    ai_reply = response['message']['content']

    chat_history.append({
        'role': 'assistant',
        'content': ai_reply
    })

    return ai_reply

# ─────────────────────────────────────────
# MAIN PROGRAM
# ─────────────────────────────────────────

def main():
    print_welcome()

    chat_history = [
        {'role': 'system', 'content': SYSTEM_PROMPT}
    ]

    while True:
        user_input = input(f"{USER_NAME}: ").strip()

        if not user_input:
            continue

        if user_input.lower() == '/quit':
            print(f"\n{AI_NAME}: Goodbye {USER_NAME}! Have a great day! 👋\n")
            break

        elif user_input.lower() == '/help':
            print_help()

        elif user_input.lower() == '/clear':
            print_welcome()

        elif user_input.lower() == '/save':
            save_chat(chat_history)

        else:
            print(f"\n{AI_NAME}: ", end='', flush=True)
            reply = chat(chat_history, user_input)
            print(reply)
            print()

if __name__ == "__main__":
    main()
