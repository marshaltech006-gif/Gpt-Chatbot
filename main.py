import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client with API key from environment variable
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Function to send messages to GPT and get a response
def chat_with_gpt(messages):
    response = client.chat.completions.create(
        model="gpt-4o-mini",   # Model can be changed to gpt-4.1, gpt-3.5-turbo, etc.
        messages=messages      # Conversation history
    )
    return response.choices[0].message.content  # Return assistant's reply text

if __name__ == "__main__":
    # Start conversation with a system prompt (defines assistant behavior)
    messages = [{"role": "system", "content": "You are a helpful assistant."}]

    # Run chatbot in a loop until user types 'exit' or 'quit'
    while True:
        user_input = input("You: ")

        # Exit condition
        if user_input.lower() in ["exit", "quit"]:
            print("Exiting chat... 👋")
            break

        # Add user message to conversation history
        messages.append({"role": "user", "content": user_input})

        # Get GPT response
        response = chat_with_gpt(messages)

        # Print assistant reply
        print("GPT:", response)

        # Save assistant reply to conversation history
        messages.append({"role": "assistant", "content": response})
