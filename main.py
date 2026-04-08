import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

from argparse import ArgumentParser

from lib import available_functions, call_function
from prompts import system_prompt


PROMPT_LIMIT = 20

load_dotenv()
api_key = os.environ.get('GEMINI_API_KEY')

client = genai.Client(api_key=api_key)

parser = ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

for _ in range(PROMPT_LIMIT):
    res = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=messages,
        config=types.GenerateContentConfig(
            tools=[available_functions],
            system_instruction=system_prompt
        )
    )

    if res.candidates is not None and len(res.candidates) > 0:
        for candidate in res.candidates:
            messages.append(candidate.content)

    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
        print(f"Prompt tokens: {res.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {res.usage_metadata.candidates_token_count}")

    if res.function_calls is not None and len(res.function_calls) > 0:
        function_results = []
        for function_call in res.function_calls:
            function_call_result = call_function(function_call, verbose=args.verbose)

            if function_call_result.parts is None or len(function_call_result.parts) == 0:
                raise Exception("Function call returned no content")

            if function_call_result.parts[0].function_response is None:
                raise Exception("Function call returned no content")
            if function_call_result.parts[0].function_response.response is None:
                raise Exception("Function call returned no content")

            function_results.extend(function_call_result.parts)

            if args.verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
        
        messages.append(types.Content(role="user", parts=function_results))
    else:
        print(res.text)
        exit(0)

print(f"No clean-text response from model after {PROMPT_LIMIT} prompts")
exit(1)