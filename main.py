import os
import sys
import argparse
from dotenv import load_dotenv
from google import genai
from google.genai import types

import prompts
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("Could not find the API key")

client = genai.Client(api_key=api_key)

MAX_ITERATIONS = 20

def main():
    parser = argparse.ArgumentParser(description="AI Chatbot")
    parser.add_argument("input_prompt", type=str, help="Input prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    messages = [types.Content(role="user", parts=[types.Part(text=args.input_prompt)])]

    for _ in range(MAX_ITERATIONS):
        result = client.models.generate_content(
            model="gemini-2.5-flash", 
            contents=messages, 
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=prompts.system_prompt
            )
        )

        if result.candidates:
            for candidate in result.candidates:
                messages.append(candidate.content)
        
        if not result.usage_metadata:
            raise RuntimeError("Failed to et a response from the AI Agent")

        if args.verbose:
            print(f"User prompt: {args.input_prompt}")
            print(f"Prompt tokens: {result.usage_metadata.prompt_token_count }")
            print(f"Response tokens: {result.usage_metadata.candidates_token_count  }")
        
        print(result.function_calls)

        if result.function_calls:
            function_results = []
            for fc in result.function_calls:
                fc_result = call_function(fc, args.verbose)
                if not fc_result.parts:
                    raise Exception("Error: empty parts return in function call result")
                
                if not fc_result.parts[0].function_response:
                    raise Exception("Error: no function result for parts[0]")

                if not fc_result.parts[0].function_response.response:
                    raise Exception("Error: no function response for parts[0]")

                function_results.append(fc_result.parts[0])

                if args.verbose:
                    print(f"-> {fc_result.parts[0].function_response.response}")

            messages.append(types.Content(role="user", parts=function_results))
        else:
            print(result.text)
            return
    
    print(f"We have reached the maximum number of iterations {MAX_ITERATIONS}")
    sys.exit(1)


if __name__ == "__main__":
    main()
