from query_engine import ask_ai

def leadership_summary(deals, workorders):

    prompt = """
Prepare a Founder/Leadership Update.

Include:

1. Executive Summary
2. Sales Pipeline
3. Revenue Insights
4. Work Order Status
5. Operational Risks
6. Data Quality Issues
7. Recommendations

Keep it under 250 words.
"""

    return ask_ai(prompt, deals, workorders)