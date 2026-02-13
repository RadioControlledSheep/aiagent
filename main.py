import argparse
import os

from dotenv import load_dotenv, parser
from google import genai

load_dotenv()

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
args = parser.parse_args()  # Gives us args.user_prompt

api_key = os.environ.get("GEMINI_API_KEY")
if not api_key:
    raise RuntimeError("No API key")

client = genai.Client(api_key=api_key)
user_prompt = args.user_prompt

"""This is just gargbage fake testing :)"""
# print("User prompt: " + user_prompt)
# print(f"Prompt tokens: 20")
# print(f"Response tokens: 113")
# print(
#    "Response:\nBoot.dev is an exceptional platform for backend development due to its highly interactive and project-based curriculum that instills a deep understanding of core computer science fundamentals. It provides a structured, hands-on path, guiding learners through essential concepts like data structures, algorithms, API design, database management, and system architecture through practical coding challenges and real-world projects, often utilizing languages like Go and Python. This comprehensive #and practical approach, combined with immediate feedback and a clear progression, effectively prepares individuals for industry-level backend roles by building robust problem-solving skills and practical application experience."
# )

response = client.models.generate_content(
    model="gemini-2.5-flash", contents=user_prompt
)
print(f"User prompt: {user_prompt}")
print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
print("Response:")
print(response.text)
