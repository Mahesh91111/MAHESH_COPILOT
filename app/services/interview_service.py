# services/interview_service.py

import json
import logging
from typing import Dict, Any

from groq import Groq

from app.core.config import settings
from app.prompts.interview_prompt import (
    INTERVIEW_PROMPT,
    FOLLOWUP_PROMPT,
    ANSWER_EVALUATION_PROMPT
)

logger = logging.getLogger(__name__)


def _call_llm(client, model, prompt: str) -> dict:
    """Call Groq LLM and safely parse JSON response."""
    response = client.chat.completions.create(
        model=model,
        temperature=0.3,
        max_tokens=2500,
        messages=[
            {"role": "system", "content": "You are an experienced Technical Interviewer. Return only valid JSON."},
            {"role": "user", "content": prompt}
        ]
    )
    content = response.choices[0].message.content.strip()

    # Strip markdown code fences if present
    if content.startswith("```"):
        content = content.split("```")[1]
        if content.startswith("json"):
            content = content[4:]
        content = content.strip()

    return json.loads(content)


class InterviewService:
    """
    Service to generate interview questions based on
    Resume + Job Description using Groq LLM.
    """

    def __init__(self):
        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = settings.MODEL

    def generate_questions(
        self,
        resume_data: Dict[str, Any],
        job_description: str
    ) -> Dict[str, Any]:
        try:
            resume_json = json.dumps(resume_data, indent=2)

            prompt = (
                INTERVIEW_PROMPT.template
                .replace("{resume}", resume_json)
                .replace("{job_description}", job_description)
            )

            return _call_llm(self.client, self.model, prompt)

        except json.JSONDecodeError:
            logger.exception("Invalid JSON received from LLM.")
            return {"success": False, "message": "LLM returned invalid JSON.", "data": {}}

        except Exception as e:
            logger.exception("Interview Question Generation Failed")
            return {"success": False, "message": str(e), "data": {}}

    def technical_questions(self, resume_data: Dict[str, Any], job_description: str):
        result = self.generate_questions(resume_data, job_description)
        return result.get("technical_questions", [])

    def hr_questions(self, resume_data: Dict[str, Any], job_description: str):
        result = self.generate_questions(resume_data, job_description)
        return result.get("hr_questions", [])

    def coding_questions(self, resume_data: Dict[str, Any], job_description: str):
        result = self.generate_questions(resume_data, job_description)
        return result.get("coding_questions", [])

    def scenario_questions(self, resume_data: Dict[str, Any], job_description: str):
        result = self.generate_questions(resume_data, job_description)
        return result.get("scenario_questions", [])

    def followup_questions(self, question: str):
        try:
            prompt = FOLLOWUP_PROMPT.template.replace("{question}", question)
            result = _call_llm(self.client, self.model, prompt)
            return result.get("follow_up_questions", [])
        except Exception as e:
            logger.exception("Follow-up question generation failed")
            return {"success": False, "message": str(e)}

    def evaluate_answer(self, question: str, answer: str):
        try:
            prompt = (
                ANSWER_EVALUATION_PROMPT.template
                .replace("{question}", question)
                .replace("{answer}", answer)
            )
            return _call_llm(self.client, self.model, prompt)
        except Exception as e:
            logger.exception("Answer evaluation failed")
            return {"success": False, "message": str(e)}


# Singleton Instance
interview_service = InterviewService()
