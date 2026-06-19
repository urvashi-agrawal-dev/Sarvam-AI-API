from sarvam_client import ask_sarvam
import json
def evaluate_answer(question,answer):
    prompt=f"""
Evaluate this interview answer.
Question:
{question}
Candidate Answer:
{answer}
Output ONLY valid JSON.
{{
    "technical_score":0,
    "communication_score":0,
    "completeness_score":0,
    "feedback":""
}}
"""
    response=ask_sarvam(prompt)
    print("\nSARVAM RESPONSE:")
    print(response)
    print("-" * 50)
    try:
        return json.loads(response)
    except:
        return{
            "technical_score":0,
            "communication_score":0,
            "completeness_score":0,
            "feedback":response
        }