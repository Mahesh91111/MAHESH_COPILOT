"""
=========================================================
Offer Letter Prompt Templates
AI HR Copilot
=========================================================
"""

from langchain_core.prompts import PromptTemplate


OFFER_PROMPT = PromptTemplate(
    input_variables=[
        "candidate_name", "designation", "department",
        "location", "employment_type", "salary",
        "joining_date", "company_name", "hr_name"
    ],
    template="""
You are an experienced Human Resources Manager.

Generate a professional Offer Letter.

-------------------------------------------------------
Candidate Information
-------------------------------------------------------
Candidate Name: {candidate_name}
Designation: {designation}
Department: {department}
Location: {location}
Employment Type: {employment_type}
Annual Salary: {salary}
Joining Date: {joining_date}
Company Name: {company_name}
HR Manager: {hr_name}

-------------------------------------------------------
Instructions
-------------------------------------------------------
Generate a professional offer letter including:
1. Offer Letter Title
2. Date
3. Candidate Name and Congratulations Message
4. Position, Department, Work Location
5. Employment Type and Annual Compensation
6. Joining Date and Reporting Manager
7. Working Hours and Company Policies
8. Confidentiality Clause and Terms
9. Acceptance Instructions
10. HR Signature

Write in professional business language.
Return only the Offer Letter text. Do not return JSON.
"""
)


SALARY_NEGOTIATION_PROMPT = PromptTemplate(
    input_variables=["candidate_name", "current_salary", "expected_salary", "budget"],
    template="""
You are an HR Manager.

Candidate Name: {candidate_name}
Current Salary: {current_salary}
Expected Salary: {expected_salary}
Company Budget: {budget}

Provide:
1. Salary Analysis
2. Suggested Offer
3. Negotiation Strategy

Return ONLY valid JSON. Example:

{{
    "recommended_salary": "10 LPA",
    "reason": "Market standard",
    "negotiation_tip": "Offer performance bonus."
}}
"""
)


ACCEPTANCE_EMAIL_PROMPT = PromptTemplate(
    input_variables=["candidate_name", "designation", "company_name"],
    template="""
Write a professional email asking the candidate to accept the offer letter.

Candidate: {candidate_name}
Designation: {designation}
Company: {company_name}

Return only the email content.
"""
)


OFFER_SUMMARY_PROMPT = PromptTemplate(
    input_variables=["offer_letter"],
    template="""
Summarize the following offer letter.

Offer Letter:
{offer_letter}

Return ONLY valid JSON. Example:

{{
    "designation": "AI Engineer",
    "salary": "10 LPA",
    "joining_date": "01-Aug-2026",
    "location": "Hyderabad",
    "employment_type": "Full-Time"
}}
"""
)


WELCOME_PROMPT = PromptTemplate(
    input_variables=["candidate_name", "company_name"],
    template="""
Generate a professional welcome message.

Candidate: {candidate_name}
Company: {company_name}

Keep the message short, professional, and welcoming.
"""
)
