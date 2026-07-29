"""
=========================================================
Skill Gap Prompt Templates
AI HR Copilot
=========================================================
"""

from langchain_core.prompts import PromptTemplate


# ==========================================================
# Skill Gap Analysis Prompt
# ==========================================================

SKILL_GAP_PROMPT = PromptTemplate(
    input_variables=[
        "resume",
        "job_description"
    ],
    template="""
You are a Senior Technical Recruiter and Career Mentor.

Your responsibility is to compare the candidate's Resume
with the Job Description.

--------------------------------------------------------
CANDIDATE RESUME
--------------------------------------------------------

{resume}

--------------------------------------------------------
JOB DESCRIPTION
--------------------------------------------------------

{job_description}

--------------------------------------------------------
Tasks
--------------------------------------------------------

Analyze the Resume carefully.

Generate the following:

1. Missing Technical Skills

2. Candidate Strengths

3. Candidate Weaknesses

4. Recommended Courses

5. Learning Roadmap

6. Final Recommendation

--------------------------------------------------------
Rules
--------------------------------------------------------

• Compare skills exactly with the Job Description.

• Identify important missing technologies.

• Consider experience level.

• Consider projects.

• Consider certifications.

• Recommend only industry-recognized courses.

• Learning roadmap should be practical.

• Recommendation should be:

SELECT

or

REJECT

--------------------------------------------------------
Return ONLY valid JSON

{
    "missing_skills":[
        "Docker",
        "AWS",
        "Kubernetes"
    ],

    "strengths":[
        "Strong Python",
        "Good SQL knowledge",
        "FastAPI development"
    ],

    "weaknesses":[
        "No Cloud Experience",
        "No DevOps knowledge"
    ],

    "recommended_courses":[
        {
            "course":"Docker Essentials",
            "provider":"Docker"
        },
        {
            "course":"AWS Cloud Practitioner",
            "provider":"AWS"
        },
        {
            "course":"Kubernetes Fundamentals",
            "provider":"Linux Foundation"
        }
    ],

    "learning_roadmap":[
        "Week 1 - Docker",
        "Week 2 - AWS",
        "Week 3 - Kubernetes",
        "Week 4 - Build Cloud Project"
    ],

    "recommendation":"SELECT",

    "reason":"Candidate has strong backend skills but needs Cloud knowledge."
}

Do not return Markdown.

Do not explain anything.

Return JSON only.
"""
)


# ==========================================================
# Missing Skills Prompt
# ==========================================================

MISSING_SKILLS_PROMPT = PromptTemplate(
    input_variables=[
        "resume",
        "job_description"
    ],
    template="""
Compare the Resume with the Job Description.

Resume

{resume}

Job Description

{job_description}

Return only the missing skills.

Return JSON.

{
    "missing_skills":[]
}
"""
)


# ==========================================================
# Strength Analysis Prompt
# ==========================================================

STRENGTH_PROMPT = PromptTemplate(
    input_variables=[
        "resume"
    ],
    template="""
Analyze the candidate's Resume.

Resume

{resume}

Identify the candidate's strengths.

Return JSON.

{
    "strengths":[]
}
"""
)


# ==========================================================
# Weakness Analysis Prompt
# ==========================================================

WEAKNESS_PROMPT = PromptTemplate(
    input_variables=[
        "resume",
        "job_description"
    ],
    template="""
Analyze the Resume.

Compare with Job Description.

Return candidate weaknesses.

Return JSON.

{
    "weaknesses":[]
}
"""
)


# ==========================================================
# Course Recommendation Prompt
# ==========================================================

COURSE_PROMPT = PromptTemplate(
    input_variables=[
        "missing_skills"
    ],
    template="""
Recommend industry-recognized courses
for the following missing skills.

Missing Skills

{missing_skills}

Return JSON.

{
    "recommended_courses":[
        {
            "course":"",
            "provider":""
        }
    ]
}
"""
)


# ==========================================================
# Learning Roadmap Prompt
# ==========================================================

LEARNING_ROADMAP_PROMPT = PromptTemplate(
    input_variables=[
        "missing_skills"
    ],
    template="""
Create a 6-week learning roadmap
for the following missing skills.

Missing Skills

{missing_skills}

Return JSON.

{
    "learning_roadmap":[]
}
"""
)


# ==========================================================
# Recommendation Prompt
# ==========================================================

RECOMMENDATION_PROMPT = PromptTemplate(
    input_variables=[
        "resume",
        "job_description"
    ],
    template="""
Compare the Resume with the Job Description.

Return

Recommendation

Reason

Return JSON.

{
    "recommendation":"SELECT",

    "reason":"Excellent backend experience."
}
"""
)