import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Initialize the two distinct model clients
openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

groq_client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"  # Points the standard OpenAI SDK to Groq infrastructure
)

def generate_email(intent, facts, tone, strategy="model_a"):
    facts_str = "\n".join([f"- {fact}" for fact in facts])
    
    # Advanced Prompt Template applied uniformly to both models
    system_prompt = (
        "You are an expert Corporate Communications Director. Your job is to draft precise, "
        "professional emails based on an Intent, Key Facts, and a requested Tone.\n\n"
        "CRITICAL RULES:\n"
        "1. You must integrate ALL provided Key Facts seamlessly. Do not miss any.\n"
        "2. Adopt the requested Tone precisely.\n"
        "3. Structure the output clearly with a Subject line, professional greeting, clean paragraph body, and explicit sign-off.\n\n"
        "--- EXAMPLE 1 ---\n"
        "Intent: Request status update on project scope document\n"
        "Tone: Polite and direct\n"
        "Key Facts:\n- The review was due yesterday.\n- The client onboarding meeting depends on it.\n"
        "Output:\n"
        "Subject: Status Update Requested: Project Scope Document\n\n"
        "Hi Team,\n\n"
        "I hope this message finds you well. I wanted to follow up on the status of the project scope document, which was due for review yesterday.\n\n"
        "As we prepare for our upcoming client onboarding session, having this finalized text is critical to ensure alignment. Could you please provide an update on your timeline for completion?\n\n"
        "Thank you for your effort,\n\n[Your Name]"
    )
    user_prompt = f"Intent: {intent}\nTone: {tone}\nKey Facts:\n{facts_str}\nOutput:"

    try:
        if strategy == "model_a":
            # MODEL A: OpenAI (GPT-4o-Mini)
            response = openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3
            )
            return response.choices[0].message.content.strip()
            
        else:
            # MODEL B: Groq (Llama 3.1 8B Instant)
            response = groq_client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=0.3
            )
            return response.choices[0].message.content.strip()
            
    except Exception as e:
        print(f"Error calling API for {strategy}: {e}")
        return "ERROR GENERATING EMAIL"

if __name__ == "__main__":
    print("Testing Model B (Groq Llama-3.1)...")
    print(generate_email("Test sync", ["Fact 1", "Fact 2"], "Formal", strategy="model_b"))