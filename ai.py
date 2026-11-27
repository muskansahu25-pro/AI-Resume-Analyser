import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_resume(resume_text, user_goal):
    prompt = f"""
    
You are a senior softwere engineer and hiring manager.

Evaluate the resume based on the user's goal.

User goal: "{user_goal}"

STRICT RULES:
- Extractonly relevant skills for this goal
- REMOVE irrelevant tools [excel for backed, etc]
- Identify real gaps
- Generate roadmap only for missing fields
- Make output DIFFERENT based on goal

Return only JSON:
{{
    
    "skills":[],
    "missing_skills":[],
    "roadmap": [],
    "interview_questions":[] 
       
}}
Resume:
{resume_text}

"""
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash",
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.3,
                response_mime_type="application/json",
            ),
        )
        content = response.text.strip()
        
        start = content.find("{")
        end = content.rfind("}")+1
        
        return json.loads(content[start:end])
    
    except Exception as e:
        return {
            "skills":[],
            "missing_skills":[],
            "roadmap":[],
            "interview_questions":[],
            "error": str(e)
        }