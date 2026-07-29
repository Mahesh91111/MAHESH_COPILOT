import json

from groq import Groq

from app.core.config import settings
from app.prompts.resume_prompt import RESUME_ANALYSIS_PROMPT


class GroqService:

    def __init__(self):
        self.client = Groq(api_key=settings.GROQ_API_KEY)
        self.model = settings.MODEL

    def analyze_resume(self, resume_text: str) -> dict:
        """
        Analyze resume using Groq LLM and return structured JSON.
        """
        prompt = RESUME_ANALYSIS_PROMPT.replace("{resume}", resume_text)

        response = self.client.chat.completions.create(
            model=self.model,
            max_tokens=4000,
            temperature=0.1,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert HR recruiter. "
                        "Always respond with complete, valid JSON only. "
                        "Never truncate your response. "
                        "Never add explanation outside the JSON."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
        )

        result = response.choices[0].message.content.strip()

        # Strip markdown fences if present
        if result.startswith("```"):
            result = result.split("```")[1]
            if result.startswith("json"):
                result = result[4:]
            result = result.strip()

        try:
            return json.loads(result)
        except json.JSONDecodeError:
            return {
                "candidate_name": None,
                "email": None,
                "phone": None,
                "skills": [],
                "education": [],
                "experience": None,
                "summary": result,
                "resume_score": 0
            }

    @staticmethod
    def generate(prompt: str) -> str:
        """
        Generic static method for prompt-based generation.
        Used by MatchingService for JD matching, skill gap, scoring etc.
        """
        client = Groq(api_key=settings.GROQ_API_KEY)

        response = client.chat.completions.create(
            model=settings.MODEL,
            max_tokens=4000,
            temperature=0.1,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are an expert HR analyst. "
                        "Always respond with complete, valid JSON only. "
                        "Do NOT truncate arrays or strings. "
                        "Do NOT add any text outside the JSON object. "
                        "Never add explanation or markdown. "
                        "Return only a single complete JSON object."
                    )
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
        )

        return response.choices[0].message.content.strip()
