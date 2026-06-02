import os

from dotenv import load_dotenv
from google import genai
from google.genai import types


load_dotenv()


def get_client():
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Add it to a .env file in the project root."
        )

    return genai.Client(api_key=api_key)


def ask_gemini(
    prompt: str,
    model: str = "gemini-2.5-flash",
    response_mime_type: str | None = None,
) -> str:
    client = get_client()
    config = None

    if response_mime_type:
        config = types.GenerateContentConfig(
            response_mime_type=response_mime_type
        )

    response = client.models.generate_content(
        model=model,
        contents=prompt,
        config=config,
    )
    return response.text or ""
