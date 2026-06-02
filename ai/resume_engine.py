import json

from pypdf import PdfReader

from ai.gemini_service import ask_gemini


def extract_resume_text(uploaded_file) -> str:
    reader = PdfReader(uploaded_file)
    pages = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages.append(text.strip())

    return "\n\n".join(pages)


def analyze_resume_text(resume_text: str) -> dict:
    if not resume_text.strip():
        return {
            "score": 0,
            "strengths": [],
            "improvements": ["No readable resume text was found."],
            "missing_skills": [],
            "ats_keywords": [],
            "project_suggestions": [],
            "summary": "Upload a text-readable PDF resume and try again.",
        }

    prompt = f"""
You are an AI resume evaluator for campus placement preparation.

Analyze the resume and return only valid JSON with this exact schema:
{{
  "score": 0,
  "strengths": [],
  "improvements": [],
  "missing_skills": [],
  "ats_keywords": [],
  "project_suggestions": [],
  "summary": ""
}}

Rules:
- score must be an integer from 0 to 100.
- strengths, improvements, missing_skills, ats_keywords, and project_suggestions must be arrays of short strings.
- summary must be 2 to 4 sentences.
- Do not include markdown.
- Do not include text outside the JSON.

Resume:
{resume_text}
"""

    response = ask_gemini(prompt)
    return _parse_json_response(response)


def analyze_resume_file(uploaded_file) -> dict:
    resume_text = extract_resume_text(uploaded_file)
    return analyze_resume_text(resume_text)


def _parse_json_response(response: str) -> dict:
    cleaned = response.strip()

    if cleaned.startswith("```json"):
        cleaned = cleaned.removeprefix("```json").removesuffix("```").strip()
    elif cleaned.startswith("```"):
        cleaned = cleaned.removeprefix("```").removesuffix("```").strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return {
            "score": 0,
            "strengths": [],
            "improvements": ["Gemini returned a response that could not be parsed as JSON."],
            "missing_skills": [],
            "ats_keywords": [],
            "project_suggestions": [],
            "summary": response.strip(),
        }
