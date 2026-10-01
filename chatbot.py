print("code is running")

from google import genai
from dotenv import load_dotenv
import os


load_dotenv()

api_key = os.getenv("API_KEY")


if not api_key:
    raise ValueError("GEMINI_API_KEY was not found in the .env file")


client = genai.Client(api_key=api_key)


def get_response(user_input , previous_id= None):
        try:

            if previous_id is None:

                response = client.interactions.create(
                    model="gemini-3.6-flash",
                    input=user_input
                )

            else:

                response = client.interactions.create(
                    model="gemini-3.6-flash",
                    input=user_input,
                    previous_interaction_id=previous_id
                )

            previous_id = response.id

            return response.output_text, response.id

        except Exception as e:
            print("Error:", e)

        

def run_chatbot():


    print("🤖 Gemini Chatbot")
    print("Type 'quit' to exit.\n")

    previous_id = None

    while True: 
        user_input = input("You: ").strip()

        if user_input.lower() in ["quit", "exit", "bye"]:
            print("AI: Goodbye!")
            break


        if not user_input:
            continue

        try:
            answer, previous_id = get_response(user_input, previous_id)

            print("AI:", answer)
        
        except Exception as e:
            print("Error:", e)
    



if __name__ == "__main__":
        run_chatbot()