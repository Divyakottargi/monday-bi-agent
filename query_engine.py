import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")

def ask_ai(question, deals_df, work_df):

    prompt = f"""
You are the CEO's Business Intelligence Assistant.

Deals Data:

{deals_df.to_string(index=False)}

Work Orders Data:

{work_df.to_string(index=False)}

Instructions:
- Answer professionally.
- Handle missing values.
- Give insights.
- Mention risks.
- If asked for leadership update, prepare an executive summary.
- Never make up numbers.

Question:
{question}
"""

    response = model.generate_content(prompt)

    return response.text