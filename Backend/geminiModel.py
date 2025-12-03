from google import genai
import os
from dotenv import load_dotenv

load_dotenv()
client = genai.Client(api_key=os.getenv("API_KEY"))

def chat_model(userInput: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=userInput,
            config=genai.types.GenerateContentConfig(
                tools=[{"google_search": {}}]
            )
        )

        return response.text
    except Exception as e:
        return f"Error from AI: {str(e)}"
