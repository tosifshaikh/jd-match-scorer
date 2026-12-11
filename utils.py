import pdfplumber
import streamlit as st
from openai import OpenAI, RateLimitError,APIError
from openai.types.chat import ChatCompletionUserMessageParam
import json

def extract_pdf_text(uploaded_file):
    text_parts = []
    with pdfplumber.open(uploaded_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
    return "\n".join(text_parts)

def get_groc_client():
    return OpenAI(
        base_url="https://api.groq.com/openai/v1",
        api_key=st.secrets["GROQ_API_KEY"],
    )
def analyze_match(resume_text, job_description):
    client = get_groc_client()

    system_msg = (
        "You are a strict JSON API. You must respond with ONLY a JSON object, "
        "no markdown, no prose, no explanations. The schema is: "
        '{"score": <integer 0-100>, "missing_keywords": ["keyword1", "keyword2"]}'
    )
    user_msg = f"""Compare this resume to the job description.
Return the match score and a list of important keywords/skills from the JD that are missing from the resume.

RESUME:
{resume_text[:2500]}

JOB DESCRIPTION:
{job_description[:2500]}
"""

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=[
                {"role": "system", "content": system_msg},
                {"role": "user", "content": user_msg},
            ],
            temperature=0.2,
            response_format={"type": "json_object"},
        )
        content = response.choices[0].message.content
        if not content:
            return "ERROR: The model returned no content."
        return content
    except RateLimitError:
        return "ERROR: Rate limit reached. Please wait a minute and try again."
    except APIError as e:
        return f"ERROR: API error — {e}"

def parse_result(raw_text):
    try:
        data = json.loads(raw_text)
        score = int(data.get("score"))
        score = max(0, min(100, score))
        keywords = [str(k).strip() for k in data.get("missing_keywords", []) if str(k).strip()]
        return score, keywords
    except (json.JSONDecodeError, TypeError, ValueError):
        return None, []


