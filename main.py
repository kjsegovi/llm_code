import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions
from prompts import system_prompt

MODEL = "gemini-3-flash-preview"

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError

parser = argparse.ArgumentParser(description="Input for LLM_CODE")
parser.add_argument(
    "user_prompt", type=str, help="User prompt with no flags. Just the text"
)
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
verbose = args.verbose

client = genai.Client(api_key=api_key)

config = types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt
)

response = client.models.generate_content(
    model=MODEL,
    contents=messages,
    config=config,
)

if response.usage_metadata:
    if response.function_calls:
        for func in response.function_calls:
            print(f"Calling function: {func.name}({func.args})")
    if verbose:
        print(f"User prompt: {messages}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    print(f"Response:\n{response.text}")
else:
    raise RuntimeError("The response was None.")
