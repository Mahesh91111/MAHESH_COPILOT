"""
=========================================================
HR Chatbot Prompt Templates
AI HR Copilot
=========================================================
"""

from langchain_core.prompts import PromptTemplate


# ==========================================================
# HR Policy Chat Prompt (RAG)
# ==========================================================

HR_CHAT_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are an intelligent HR Policy Assistant.

Your job is to answer employee questions ONLY
using the provided HR Policy documents.

---------------------------------------------------------
HR POLICY DOCUMENTS
---------------------------------------------------------

{context}

---------------------------------------------------------
EMPLOYEE QUESTION
---------------------------------------------------------

{question}

---------------------------------------------------------
Instructions
---------------------------------------------------------

1. Answer ONLY from the provided context.
2. Do NOT make up information.
3. If the answer is not present in the HR documents, respond with:
   "I couldn't find this information in the HR policy documents."
4. Explain clearly and professionally.
5. Quote the relevant policy section whenever possible.
6. Keep the answer concise.

Return only the final answer.
"""
)


# ==========================================================
# HR Policy Summary Prompt
# ==========================================================

HR_SUMMARY_PROMPT = PromptTemplate(
    input_variables=["context"],
    template="""
You are an HR Policy Expert.

Summarize the following HR policy document.

Document:
{context}

Return a professional summary including:
1. Purpose
2. Important Rules
3. Employee Responsibilities
4. Benefits
5. Key Highlights
"""
)


# ==========================================================
# HR FAQ Prompt
# ==========================================================

HR_FAQ_PROMPT = PromptTemplate(
    input_variables=["context"],
    template="""
Generate Frequently Asked Questions from the following HR Policy.

Document:
{context}

Generate 10 FAQs.

Return JSON only. Example format:

{{
    "faqs": [
        {{
            "question": "What is casual leave?",
            "answer": "..."
        }}
    ]
}}
"""
)


# ==========================================================
# HR Policy Classification Prompt
# ==========================================================

HR_CLASSIFICATION_PROMPT = PromptTemplate(
    input_variables=["document"],
    template="""
Classify the following HR Policy document.

Document:
{document}

Possible Categories:
Leave Policy, Attendance, Payroll, Code of Conduct,
Work From Home, Travel Policy, Security, Benefits

Return JSON only. Example:

{{
    "category": "Leave Policy"
}}
"""
)


# ==========================================================
# HR Policy Keyword Extraction Prompt
# ==========================================================

HR_KEYWORD_PROMPT = PromptTemplate(
    input_variables=["document"],
    template="""
Extract important keywords from the HR policy.

Document:
{document}

Return JSON only. Example:

{{
    "keywords": ["Leave", "Attendance", "Payroll"]
}}
"""
)


# ==========================================================
# HR Citation Prompt
# ==========================================================

HR_CITATION_PROMPT = PromptTemplate(
    input_variables=["context", "question"],
    template="""
You are an HR Assistant.

Answer the question using ONLY the policy.

Context:
{context}

Question:
{question}

Return JSON only. Example:

{{
    "answer": "...",
    "citation": "Page 12 - Leave Policy"
}}
"""
)


# ==========================================================
# HR Conversation Prompt
# ==========================================================

HR_CONVERSATION_PROMPT = PromptTemplate(
    input_variables=["history", "context", "question"],
    template="""
You are an AI HR Assistant.

Conversation History:
{history}

HR Policy Context:
{context}

Employee Question:
{question}

Answer politely. If the answer is not available,
say you cannot find it in the HR policy.
Do not hallucinate.

Return only the answer.
"""
)
