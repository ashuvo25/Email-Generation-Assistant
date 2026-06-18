import json
import pandas as pd
from generator import generate_email
from evaluator import judge_metric, RUBRICS

def run_experiment():
    print(f"model_a : Chatgpt 4o mini")
    print(f"model_b : Llama 3.1 8B Instant")
    with open("dataset.json", "r") as f:
        dataset = json.load(f)
        
    records = []
    strategies = ["model_a", "model_b"]
    
    print("🚀 Initiating Automated Multi-Model Strategy Evaluation Loop...")
    
    for strategy in strategies:
        print(f"\nProcessing execution run for: {strategy.upper()}...")
        for item in dataset:
            print(f"  -> Testing Scenario ID: {item['id']}")
            
            # Generate email
            ai_email = generate_email(item['intent'], item['key_facts'], item['tone'], strategy=strategy)
            
            # Evaluate individual metrics using LLM-as-a-judge
            f_recall = judge_metric("Fact Recall Accuracy", RUBRICS["fact_recall"], item['intent'], item['key_facts'], item['tone'], item['human_reference'], ai_email)
            t_align = judge_metric("Tone Alignment Score", RUBRICS["tone_alignment"], item['intent'], item['key_facts'], item['tone'], item['human_reference'], ai_email)
            s_clarity = judge_metric("Structural Clarity", RUBRICS["structural_clarity"], item['intent'], item['key_facts'], item['tone'], item['human_reference'], ai_email)
            
            records.append({
                "Strategy": strategy,
                "Scenario_ID": item['id'],
                "Intent": item['intent'],
                "Tone": item['tone'],
                "Generated_Email": ai_email,
                "Fact_Recall_Score": f_recall["score"],
                "Fact_Recall_Reasoning": f_recall["reasoning"],
                "Tone_Score": t_align["score"],
                "Tone_Reasoning": t_align["reasoning"],
                "Clarity_Score": s_clarity["score"],
                "Clarity_Reasoning": s_clarity["reasoning"]
            })
            
    # Save raw outputs to Dataframe and export to CSV
    df = pd.DataFrame(records)
    df.to_csv("evaluation_results.csv", index=False)
    print("\n✅ Raw scores written cleanly to 'evaluation_results.csv'!")
    
    # Calculate global statistical averages
    summary = df.groupby("Strategy")[["Fact_Recall_Score", "Tone_Score", "Clarity_Score"]].mean()
    print("\n--- GLOBAL RESULTS SUMMARY ---")
    print(summary)

    # Output structured JSON file containing all required Section 2.C details
    summary_dict = {
        "metric_definitions_and_logic": {
            "Fact Recall Accuracy": RUBRICS["fact_recall"],
            "Tone Alignment Score": RUBRICS["tone_alignment"],
            "Structural Clarity": RUBRICS["structural_clarity"]
        },
        "overall_averages": summary.to_dict(orient="index"),
        "raw_scores": records
    }
    
    with open("evaluation_summary.json", "w") as f:
        json.dump(summary_dict, f, indent=4)
    print("✅ Full summary report (definitions, raw scores, and averages) written to 'evaluation_summary.json'!")

if __name__ == "__main__":
    run_experiment() 