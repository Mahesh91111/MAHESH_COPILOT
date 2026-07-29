"""
=========================================================
JD MATCH PROMPTS
AI HR COPILOT
=========================================================
"""

from langchain_core.prompts import PromptTemplate


JD_MATCH_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
You are an Expert Technical HR Recruiter.

Compare the candidate's Resume with the Job Description.

--------------------------------------------------
RESUME
--------------------------------------------------
{resume}

--------------------------------------------------
JOB DESCRIPTION
--------------------------------------------------
{job_description}

--------------------------------------------------
Instructions
--------------------------------------------------
1. Calculate Resume Match Percentage.
2. Identify Matching Skills.
3. Identify Missing Skills.
4. Identify Strengths and Weaknesses.
5. Recommend whether the candidate should be selected.

Return ONLY valid JSON. Example:

{{
    "matching_score": 92,
    "matched_skills": ["Python", "FastAPI", "SQL"],
    "missing_skills": ["Docker", "AWS"],
    "strengths": ["..."],
    "weaknesses": ["..."],
    "recommendation": "SELECT",
    "reason": "Excellent match for the role."
}}

Return JSON only. Do not return Markdown.
"""
)


SKILL_GAP_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
Compare the Resume with the Job Description.

Resume:
{resume}

Job Description:
{job_description}

Find:
1. Missing Skills
2. Missing Tools
3. Missing Technologies
4. Missing Certifications
5. Learning Roadmap

Return ONLY valid JSON. Example:

{{
    "missing_skills": ["Docker", "AWS"],
    "courses": ["Docker Fundamentals", "AWS Practitioner"],
    "roadmap": ["Week 1 - Docker", "Week 2 - AWS"]
}}
"""
)


RESUME_SCORE_PROMPT = PromptTemplate(
    input_variables=["resume"],
    template="""
You are a Professional HR Recruiter.

Analyze the Resume and give a score out of 100.

Resume:
{resume}

Evaluate: Skills, Projects, Experience, Education, Certifications, Communication.

Return ONLY valid JSON. Example:

{{
    "resume_score": 88,
    "feedback": "Strong Python skills but Docker is missing."
}}
"""
)


RANKING_PROMPT = PromptTemplate(
    input_variables=["job_description", "candidate_resumes"],
    template="""
You are an AI Hiring Assistant.

Rank all candidates for the following job.

Job Description:
{job_description}

Candidate Resumes:
{candidate_resumes}

Return ONLY valid JSON. Example:

[
    {{"name": "John", "score": 97, "rank": 1}},
    {{"name": "David", "score": 92, "rank": 2}}
]
"""
)


RECOMMENDATION_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
Analyze the Resume and compare with the Job Description.

Resume:
{resume}

Job Description:
{job_description}

Return ONLY valid JSON. Example:

{{
    "recommendation": "SELECT",
    "reason": "Excellent backend experience."
}}
"""
)
