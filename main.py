import os
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("Gemini Api key is not added")

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

    # prompt = "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum."
    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(
        model="gemini-2.5-flash", contents=messages
    )

    if args.verbose:
        print("User prompt: %s" % args.user_prompt)
        print("Prompt tokens: %s" % response.usage_metadata.prompt_token_count)
        print("Response tokens: %s" % response.usage_metadata.candidates_token_count)
        print("Response:")
        print(response.text)


if __name__ == "__main__":
    main()
