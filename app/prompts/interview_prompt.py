"""
=========================================================
Interview Prompt Templates
AI HR Copilot
=========================================================
"""

from langchain_core.prompts import PromptTemplate


INTERVIEW_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
You are a Senior Technical Interview Panel Member.

Generate interview questions based on the Resume and Job Description.

--------------------------------------------------------
Candidate Resume
--------------------------------------------------------
{resume}

--------------------------------------------------------
Job Description
--------------------------------------------------------
{job_description}

--------------------------------------------------------
Instructions
--------------------------------------------------------
Generate:
1. 10 Technical Questions
2. 5 HR Questions
3. 5 Coding Questions
4. 5 Scenario-Based Questions

Difficulty: Medium to Hard

Return ONLY valid JSON. Example:

{{
    "technical_questions": ["...", "..."],
    "hr_questions": ["...", "..."],
    "coding_questions": ["...", "..."],
    "scenario_questions": ["...", "..."]
}}

Return JSON only. Do not explain anything.
"""
)


TECHNICAL_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
Generate 10 Technical Interview Questions.

Resume:
{resume}

Job Description:
{job_description}

Difficulty: Medium to Hard

Return ONLY valid JSON. Example:

{{
    "technical_questions": ["...", "..."]
}}
"""
)


HR_PROMPT = PromptTemplate(
    input_variables=["resume"],
    template="""
Generate 5 HR Interview Questions based on the resume.

Resume:
{resume}

Evaluate: Communication, Leadership, Problem Solving, Conflict Resolution, Team Work.

Return ONLY valid JSON. Example:

{{
    "hr_questions": ["...", "..."]
}}
"""
)


CODING_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
Generate 5 Coding Interview Questions.

Resume:
{resume}

Job Description:
{job_description}

Difficulty: Medium to Hard

Return ONLY valid JSON. Example:

{{
    "coding_questions": ["...", "..."]
}}
"""
)


SCENARIO_PROMPT = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""
Generate 5 Scenario-Based Interview Questions.

Resume:
{resume}

Job Description:
{job_description}

Evaluate: Architecture, System Design, Debugging, Performance, Scalability.

Return ONLY valid JSON. Example:

{{
    "scenario_questions": ["...", "..."]
}}
"""
)


FOLLOWUP_PROMPT = PromptTemplate(
    input_variables=["question"],
    template="""
You are a Senior Technical Interviewer.

Generate 3 follow-up questions for the following interview question.

Question:
{question}

Return ONLY valid JSON. Example:

{{
    "follow_up_questions": ["...", "...", "..."]
}}
"""
)


ANSWER_EVALUATION_PROMPT = PromptTemplate(
    input_variables=["question", "answer"],
    template="""
You are an Expert Interviewer.

Evaluate the candidate's answer.

Question:
{question}

Candidate Answer:
{answer}

Return ONLY valid JSON. Example:

{{
    "score": 95,
    "strengths": ["..."],
    "weaknesses": ["..."],
    "feedback": "..."
}}
"""
)
