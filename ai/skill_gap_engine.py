import json

from ai.gemini_service import ask_gemini


def analyze_skill_gap(role: str, current_skills: str) -> dict:
    if not role.strip():
        return _empty_result("Select a target role before analyzing skill gaps.")

    if not current_skills.strip():
        return _empty_result("Enter your current skills before analyzing skill gaps.")

    prompt = f"""
You are an AI placement career mentor.

Analyze the student's current skills against the target role and return only valid JSON
with this exact schema:
{{
  "existing_skills": [],
  "missing_technical_skills": [],
  "missing_soft_skills": [],
  "learning_plan": [],
  "project_recommendations": [],
  "interview_priorities": [],
  "summary": ""
}}

Rules:
- existing_skills must list skills the student already has that match the target role.
- missing_technical_skills must list important technical gaps.
- missing_soft_skills must list communication, teamwork, problem solving, or placement-readiness gaps.
- learning_plan must be a practical 30-day plan split into short action items.
- project_recommendations must suggest portfolio projects for the target role.
- interview_priorities must list topics to prepare first.
- All arrays must contain short strings.
- summary must be 2 to 4 sentences.
- Do not include markdown.
- Do not include text outside the JSON.

Target role:
{role}

Current skills:
{current_skills}
"""

    response = ask_gemini(prompt)
    return _parse_json_response(response)


def _empty_result(message: str) -> dict:
    return {
        "existing_skills": [],
        "missing_technical_skills": [],
        "missing_soft_skills": [],
        "learning_plan": [],
        "project_recommendations": [],
        "interview_priorities": [],
        "summary": message,
    }


def _parse_json_response(response: str) -> dict:
    cleaned = response.strip()

    if cleaned.startswith("```json"):
        cleaned = cleaned.removeprefix("```json").removesuffix("```").strip()
    elif cleaned.startswith("```"):
        cleaned = cleaned.removeprefix("```").removesuffix("```").strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        result = _empty_result(
            "Gemini returned a response that could not be parsed as JSON."
        )
        result["summary"] = response.strip()
        return result
