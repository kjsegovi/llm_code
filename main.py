import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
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

# only 50 iters for rate limiting (yes I know I need to implement a better one)
for _ in range(50):
    response = client.models.generate_content(
        model=MODEL,
        contents=messages,
        config=config,
    )

    if response.candidates and response.candidates[0].content:
        messages.append(response.candidates[0].content)

    function_results = []
    if response.usage_metadata:
        if response.function_calls:
            for func in response.function_calls:
                function_call_result = call_function(func, verbose)
                function_parts = function_call_result.parts
                if not function_parts:
                    raise Exception("Parts list is empty in the function_call_result")

                if not function_parts[0].function_response:
                    raise Exception("First response object is empty. Look into function call result")

                if not function_parts[0].function_response.response:
                    raise Exception("First response is empty. Might be an issue with the function call result")

                function_results.append(function_parts[0])

                if verbose:
                    print(f"-> {function_call_result.parts[0].function_response.response}")
        else:
            break
        messages.append(types.Content(role="user", parts=function_results))




    else:
        raise RuntimeError("The response was None.")
else:
    # exit failure since the iteration num > 50
    exit(1)

if verbose:
    print(f"User prompt: {messages}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

print(f"Response:\n{response.text}")