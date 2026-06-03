import os
import json

from dotenv import load_dotenv
from groq import Groq


load_dotenv()

DEFAULT_GROQ_MODEL = os.getenv("GROQ_MODEL", "llama-3.1-8b-instant")


def get_client():
    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise RuntimeError(
            "GROQ_API_KEY is missing. Add it to a .env file in the project root."
        )

    return Groq(api_key=api_key)


def ask_groq(
    prompt: str,
    model: str = DEFAULT_GROQ_MODEL,
    response_mime_type: str | None = None,
) -> str:
    client = get_client()
    request = {
        "model": model,
        "messages": [
            {
                "role": "user",
                "content": prompt,
            }
        ],
        "temperature": 0.4,
    }

    if response_mime_type == "application/json":
        request["response_format"] = {"type": "json_object"}

    completion = client.chat.completions.create(**request)

    return completion.choices[0].message.content or ""


def parse_json_response(response: str, fallback: dict) -> dict:
    cleaned = _strip_code_fence(response)

    for candidate in (cleaned, _extract_json_object(cleaned)):
        if not candidate:
            continue

        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            continue

    return fallback


def _strip_code_fence(text: str) -> str:
    cleaned = text.strip()

    if cleaned.startswith("```json"):
        return cleaned.removeprefix("```json").removesuffix("```").strip()

    if cleaned.startswith("```"):
        return cleaned.removeprefix("```").removesuffix("```").strip()

    return cleaned


def _extract_json_object(text: str) -> str:
    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1 or end <= start:
        return ""

    return text[start:end + 1]
