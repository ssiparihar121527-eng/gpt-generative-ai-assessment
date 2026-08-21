import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError(
        "OPENAI_API_KEY is not set. Add it to a .env file before running."
    )

client = OpenAI(api_key=api_key)

MODEL = "gpt-5.6-luna"

SYSTEM_INSTRUCTIONS = """
You are a helpful educational study assistant.

Explain topics for students using simple and clear language.

For every answer:
1. Give a short definition.
2. Explain the main idea in 3-5 bullet points.
3. Give one practical example.
4. End with one short revision question.

Do not invent facts. If the question is unclear, explain what information is missing.
"""


def generate_study_answer(topic):
    prompt = f"""
Topic or question:
{topic}

Create a student-friendly explanation using the required format.
"""

    response = client.responses.create(
        model=MODEL,
        instructions=SYSTEM_INSTRUCTIONS,
        input=prompt
    )

    return response.output_text


def main():
    print("=" * 50)
    print("GPT Generative AI Study Assistant")
    print("=" * 50)
    print("Type 'exit' to close the application.\n")

    while True:
        topic = input("Enter a topic or question: ").strip()

        if topic.lower() == "exit":
            print("Goodbye!")
            break

        if not topic:
            print("Please enter a topic or question.\n")
            continue

        try:
            answer = generate_study_answer(topic)

            print("\n--- GPT Response ---")
            print(answer)
            print("--------------------\n")

        except Exception as error:
            print(f"An error occurred: {error}\n")


if __name__ == "__main__":
    main()
