"""
Prompt Templates for Job Description Management
Author : AI HR Copilot
"""

from langchain_core.prompts import PromptTemplate


GENERATE_JD_PROMPT = PromptTemplate(
    input_variables=["job_title", "department", "experience", "employment_type", "location"],
    template="""
You are an experienced HR Recruiter.

Generate a professional Job Description.

Job Title: {job_title}
Department: {department}
Experience Required: {experience}
Employment Type: {employment_type}
Location: {location}

Generate:
1. Job Summary
2. Key Responsibilities
3. Required Technical Skills
4. Preferred Skills
5. Educational Qualification
6. Experience
7. Benefits
8. Hiring Process

Write in professional HR language.
"""
)


IMPROVE_JD_PROMPT = PromptTemplate(
    input_variables=["job_description"],
    template="""
You are a Senior Technical Recruiter.

Improve the following Job Description to be:
Professional, ATS Friendly, Grammatically Correct, Easy to Understand, Attractive.

Job Description:
{job_description}

Return the improved version only.
"""
)


EXTRACT_SKILLS_PROMPT = PromptTemplate(
    input_variables=["job_description"],
    template="""
You are an AI HR Assistant.

Extract only the required skills from the Job Description.

Job Description:
{job_description}

Return ONLY valid JSON. Example:

{{
    "technical_skills": ["Python", "FastAPI"],
    "soft_skills": ["Communication"],
    "tools": ["Git", "Postman"],
    "databases": ["MySQL"]
}}
"""
)


ATS_OPTIMIZATION_PROMPT = PromptTemplate(
    input_variables=["job_description"],
    template="""
You are an ATS Expert.

Analyze and improve the following Job Description for ATS.

Include: Keywords, Skills, Technologies, Responsibilities, Qualifications.

Job Description:
{job_description}

Return a structured ATS optimized Job Description.
"""
)


JD_MATCH_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
You are an AI HR Assistant.

Compare the Resume with the Job Description.

Resume:
{resume}

Job Description:
{job_description}

Return ONLY valid JSON. Example:

{{
    "matching_score": 95,
    "matched_skills": ["Python", "SQL"],
    "missing_skills": ["Docker"],
    "recommendation": "Selected",
    "reason": "..."
}}
"""
)


SKILL_GAP_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
Compare the Resume with the Job Description.

Identify Missing Skills, Tools, Certifications, and Learning Roadmap.

Resume:
{resume}

Job Description:
{job_description}

Return ONLY valid JSON.
"""
)


INTERVIEW_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
You are a Technical Interviewer.

Generate interview questions.

Resume:
{resume}

Job Description:
{job_description}

Generate:
10 Technical Questions, 5 HR Questions, 5 Scenario Questions, 5 Coding Questions.

Difficulty: Medium to Hard
"""
)


JOB_SUMMARY_PROMPT = PromptTemplate(
    input_variables=["job_description"],
    template="""
Summarize the following Job Description.

Return: Job Role, Experience, Skills, Responsibilities, Qualifications.

Job Description:
{job_description}
"""
)
