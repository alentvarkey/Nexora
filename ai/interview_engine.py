import json

from ai.gemini_service import ask_gemini


def generate_interview_question(
    domain: str,
    difficulty: str = "medium",
    previous_questions: list[str] | None = None,
) -> dict:
    if not domain.strip():
        return {
            "question": "",
            "topic": "",
            "difficulty": difficulty,
            "expected_points": [],
            "summary": "Select a domain before generating an interview question.",
        }

    previous = "\n".join(previous_questions or [])

    prompt = f"""
You are an AI technical interviewer for campus placements.

Generate one interview question and return only valid JSON with this exact schema:
{{
  "question": "",
  "topic": "",
  "difficulty": "",
  "expected_points": [],
  "summary": ""
}}

Rules:
- question must be one clear technical interview question.
- topic must be the main concept tested.
- difficulty must be easy, medium, or hard.
- expected_points must list what a good answer should include.
- summary must briefly explain why this question is useful.
- Do not repeat any previous question.
- Do not include markdown.
- Do not include text outside the JSON.

Domain:
{domain}

Difficulty:
{difficulty}

Previous questions:
{previous}
"""

    response = ask_gemini(prompt, response_mime_type="application/json")
    return _parse_question_response(response, difficulty)


def evaluate_interview_answer(domain: str, question: str, answer: str) -> dict:
    if not question.strip():
        return _empty_evaluation("Generate a question before evaluating an answer.")

    if not answer.strip():
        return _empty_evaluation("Enter an answer before requesting evaluation.")

    prompt = f"""
You are an AI technical interviewer for campus placements.

Evaluate the candidate answer and return only valid JSON with this exact schema:
{{
  "score": 0,
  "correct_points": [],
  "missing_points": [],
  "improved_answer": "",
  "next_question": "",
  "summary": ""
}}

Rules:
- score must be an integer from 0 to 10.
- correct_points must list what the candidate answered well.
- missing_points must list important gaps or corrections.
- improved_answer must be a better interview-ready answer.
- next_question must be a follow-up question in the same domain.
- summary must be 2 to 4 sentences.
- Be constructive and placement-focused.
- Do not include markdown.
- Do not include text outside the JSON.

Domain:
{domain}

Question:
{question}

Candidate answer:
{answer}
"""

    response = ask_gemini(prompt, response_mime_type="application/json")
    return _parse_evaluation_response(response)


def _empty_evaluation(message: str) -> dict:
    return {
        "score": 0,
        "correct_points": [],
        "missing_points": [],
        "improved_answer": "",
        "next_question": "",
        "summary": message,
    }


def _parse_question_response(response: str, difficulty: str) -> dict:
    fallback = {
        "question": "",
        "topic": "",
        "difficulty": difficulty,
        "expected_points": [],
        "summary": "Gemini returned a question response that could not be parsed.",
    }
    return _parse_json_response(response, fallback)


def _parse_evaluation_response(response: str) -> dict:
    return _parse_json_response(
        response,
        _empty_evaluation("Gemini returned an evaluation that could not be parsed.")
    )


def _parse_json_response(response: str, fallback: dict) -> dict:
    cleaned = response.strip()

    if cleaned.startswith("```json"):
        cleaned = cleaned.removeprefix("```json").removesuffix("```").strip()
    elif cleaned.startswith("```"):
        cleaned = cleaned.removeprefix("```").removesuffix("```").strip()

    for candidate in [cleaned, _extract_json_object(cleaned)]:
        if not candidate:
            continue

        try:
            return json.loads(candidate)
        except json.JSONDecodeError:
            continue

    return fallback


def _extract_json_object(text: str) -> str:
    start = text.find("{")
    end = text.rfind("}")

    if start == -1 or end == -1 or end <= start:
        return ""

    return text[start:end + 1]
