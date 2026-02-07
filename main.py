import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from calculator.prompts import system_prompt
from call_functions import available_functions, call_function
import sys

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
# Now we can access `args.user_prompt`
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
for _ in range(20):
    response = client.models.generate_content(
        model='gemini-2.5-flash', contents=messages,config=types.GenerateContentConfig(tools=[available_functions],system_instruction=system_prompt,temperature=0)
    )
    if response.candidates:
        for candidate in response.candidates:
            messages.append(candidate.content)

    if response.function_calls:
        function_responses=[]
        for function_call in response.function_calls:
            call_results=call_function(function_call,verbose=args.verbose)
            function_responses.append(call_results.parts[0])
        if args.verbose:
            print(f"->{call_results.parts[0].function_response.response}")

        messages.append(types.Content(role="user", parts=function_responses))
        continue
    else:
        print(response.text)
        break
else:
    print("Error: Maximum iterations reached without a final response.")
    sys.exit(1)
if response.usage_metadata is None:
    raise RuntimeError("The API request failed to return metadata")
if args.verbose:
    print(f"User prompt:{args.user_prompt}")
    print("Prompt tokens:", response.usage_metadata.prompt_token_count)
    print("Response tokens:", response.usage_metadata.candidates_token_count)

if response.function_calls:
    for function_call in response.function_calls:
        # EXECUTE THE FUNCTION
        result_content = call_function(function_call, verbose=args.verbose)

        # The instructions ask you to print the result if verbose is on
        if args.verbose:
            # Accessing the deep nested response
            print(f"-> {result_content.parts[0].function_response.response}")
