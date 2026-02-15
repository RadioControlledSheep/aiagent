import argparse
import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from call_function import available_functions, call_function
from prompts import system_prompt

load_dotenv()

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()  # Gives us args.user_prompt

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("No API key")

client = genai.Client(api_key=api_key)
user_prompt = args.user_prompt
messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions], system_instruction=system_prompt, temperature=0
    ),
)
if args.verbose:
    print(f"User prompt: {user_prompt}")
    print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
    print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

function_results = []
if response.function_calls:
    for function_call in response.function_calls:
        # print(f"Calling function: {function_call.name}({function_call.args})")
        function_call_result = call_function(function_call)
        if not function_call_result.parts:
            raise Exception("Error: .part is None")
        if not function_call_result.parts[0].function_response:
            raise Exception("Error: .part[0].function_response is None")
        if not function_call_result.parts[0].function_response.response:
            raise Exception("Error .parts[0].function_response.response is None")
            function_results.append(function_call_result.parts[0])
        if args.verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")


else:
    print("Response:")
    print(response.text)
