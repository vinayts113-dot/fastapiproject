import os
from dotenv import load_dotenv
from google import genai
from google.genai.errors import ServerError

load_dotenv()
API_KEY=os.getenv("GEM_API")

if not API_KEY:
    raise ValueError("GEM Key missing")

client=genai.Client(api_key=API_KEY)

MODEL_NAME="gemini-3.6-flash"

def ask_gemini(prompt:str):
    try:
        response=client.models.generate_content(
            model=MODEL_NAME,contents=prompt
            )
        return response.text
    except ServerError as e:
        if e.status==503:
            return "server error"

