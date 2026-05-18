import sys
import os
import argparse
import prompts
from dotenv import load_dotenv
from google.genai import types

from functions.call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

from google import genai

client = genai.Client(api_key=api_key)

system_prompt = prompts.system_prompt


def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    conversation_history = []
    # Now we can access `args.user_prompt`
    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    for _ in range(0, 15):
        print(f"round {_}")
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt, tools=[available_functions]
            ),
        )

        if response.candidates is not None and len(response.candidates) > 0:
            for candidate in response.candidates:
                conversation_history.append(candidate)

                if candidate.content:
                    messages.append(candidate.content)

        usage_metadata = response.usage_metadata
        if usage_metadata is None:
            raise RuntimeError("gemini API failed")

        prompt_token_count = usage_metadata.prompt_token_count
        candidates_token_count = usage_metadata.candidates_token_count

        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f"Prompt tokens: {prompt_token_count}")
            print(f"Response tokens: {candidates_token_count}")

        function_results = []
        if _ == 14 and response.function_calls:
            sys.exit(1)
        if not response.function_calls:
            print(response.text)
            break
        else:
            for function_call in response.function_calls:
                print(f"Calling function: {function_call.name}({function_call.args})")
                function_call_result = call_function(function_call, args.verbose)

                if function_call_result.parts == None:
                    raise Exception("Error: 'function_call_result.parts' is 'None'")

                if len(function_call_result.parts) == 0:
                    raise Exception("Error: No parts returned from function call")

                if function_call_result.parts[0].function_response == None:
                    raise Exception("Error: function_response is somehow 'None'")

                if function_call_result.parts[0].function_response.response == None:
                    raise Exception("Error: response is somehow 'None'")

                # function_results.append(
                #   function_call_result.parts[0].function_response.response
                # )
                function_results.append(function_call_result.parts[0])

                if args.verbose:
                    print(
                        f"-> {function_call_result.parts[0].function_response.response}"
                    )
        messages.append(types.Content(role="user", parts=function_results))


if __name__ == "__main__":
    main()
