import os
import json
from openai import OpenAI
from dotenv import load_dotenv 

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def judge_metric(metric_name, rubric, intent, facts, tone, reference, generated_email):
    facts_str = "\n".join([f"- {fact}" for fact in facts])
    
    judge_prompt = f"""You are an elite Quality Assurance Specialist evaluating an AI email generation system. 
You are grading the performance on a specific metric: **{metric_name}**.

[SCORING RUBRIC]
{rubric}

[INPUT SCENARIO]
- Intent: {intent}
- Requested Tone: {tone}
- Mandated Key Facts:
{facts_str}

[HUMAN REFERENCE GROUND TRUTH]
{reference}

[AI GENERATED EMAIL TO EVALUATE]
{generated_email}

Your response must be formatted strictly as a JSON object with two fields:
{{
  "reasoning": "A concise explanation of why this score was awarded based on the rubric guidelines.",
  "score": <An integer from 1 to 5 based strictly on the rubric instructions>
}}
"""
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": judge_prompt}],
            response_format={"type": "json_object"},
            temperature=0.1
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        print(f"Error running evaluator judge: {e}")
        return {"reasoning": "Failed to judge.", "score": 1}

# Define the evaluation rubrics
RUBRICS = {
    "fact_recall": """Score 5: Every single key fact from the input is seamlessly, accurately included without any false information.
Score 3-4: Included the core items but missed a minor detail, or worded it in a confusing/slightly ambiguous way.
Score 1-2: Failed to include major mandated points, or directly hallucinated completely fake metrics/facts.""",
    
    "tone_alignment": """Score 5: The writing style perfectly mirrors the requested tone (e.g. urgent feels urgent, formal sounds elite).
Score 3-4: The tone is okay, but dips into inappropriate styles (e.g. too casual when strict formality was ordered).
Score 1-2: Entirely missed the mark on tone, making the output unprofessional or counterproductive.""",
    
    "structural_clarity": """Score 5: Flawless structural packaging. Contains a distinct Subject Line, proper greeting, clear paragraphs, and clean sign-off.
Score 3-4: Missing one element (like a missing Subject line) or the paragraphs feel messy and hard to read.
Score 1-2: No visible structure. Written as a single dense wall of text, missing subject and greetings entirely."""
}