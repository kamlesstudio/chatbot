from langchain.chat_models import ChatOpenAI
from src.config import OPENAI_API_KEY, MODEL_NAME

def analyze_resume(resume_text, jd_text):
    llm = ChatOpenAI(api_key=OPENAI_API_KEY, model=MODEL_NAME, temperature=0)
    prompt = f"""
    Compare the following resume with the job description.
    Highlight:
    1. Missing skills
    2. Strengths
    3. Recommendations

    Resume:
    {resume_text}

    Job Description:
    {jd_text}
    """
    return llm.predict(prompt)
