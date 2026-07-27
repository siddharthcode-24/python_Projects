from openai import OpenAI

import os

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)
client = OpenAI(api_key=key)

def completion(user_message):
    global messages

    messages.append(
        {
            "role": "user",
            "content": user_message
        }
    )

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages
    )

    assistant_reply = response.choices[0].message.content

    messages.append(
        {
            "role": "assistant",
            "content": assistant_reply
        }
    )

    print("Jarvis:", assistant_reply)


if __name__ == "__main__":
    while True:
        question = input("You: ")

        if question.lower() in ["exit", "quit"]:
            break

        completion(question)