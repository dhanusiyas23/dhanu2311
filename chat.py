from groq import Groq

client = Groq(api_key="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")

def chatbot():
    print("👋 Hi, this is chatbot!")

    while True:
        user_input = input("you: ")

        if user_input.lower() in ("exit", "quit", "bye"):
            print("chatbot: Going to sleep 😴")
            break

        stream = client.chat.completions.create(
            model="llama-3.1-8b-instant",   
            messages=[
                {"role": "system", "content": "You are a helpful chatbot."},
                {"role": "user", "content": user_input},
            ],
            stream=True
        )

        for chunk in stream:
            print(chunk.choices[0].delta.content or "", end="", flush=True)

        print("\n")

if __name__ == "__main__":
    chatbot()
