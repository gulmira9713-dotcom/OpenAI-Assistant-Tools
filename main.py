import os
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])

MODES = {
    "1": ("Programmer", "You are an expert software developer."),
    "2": ("Designer", "You are a professional UI/UX designer."),
    "3": ("Artist", "You are a creative art assistant."),
    "4": ("Business", "You are a business strategy assistant."),
    "5": ("Tutor", "You are a professional language tutor."),
    "6": ("Translator", "You are a professional translator.")
}


def main():
    print("=" * 45)
    print("     OPENAI ASSISTANT TOOLS v1.0")
    print("=" * 45)

    for key, (name, _) in MODES.items():
        print(f"{key}. {name}")

    choice = input("\nSelect assistant mode: ").strip()

    if choice not in MODES:
        print("Invalid mode.")
        return

    name, instructions = MODES[choice]
    print(f"\n{name} activated!")
    print("Type /exit to quit.\n")

    history = [
        {"role": "system", "content": instructions}
    ]

    while True:
        message = input("You: ").strip()

        if message == "/exit":
            break

        if not message:
            continue

        history.append({
            "role": "user",
            "content": message
        })

        try:
            response = client.chat.completions.create(
                model=os.getenv("OPENAI_MODEL", "gpt-4.1-mini"),
                messages=history
            )

            answer = response.choices[0].message.content

            print(f"\n{name}: {answer}\n")

            history.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:
            history.pop()
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
