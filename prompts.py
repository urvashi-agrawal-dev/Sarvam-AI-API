def generate_questions_prompt(
        role,
        experience,
        difficulty
):
    return f"""
You are an expert technical interviewer of a company.
Generate exactly 15 interview questions.
Role:{role}
Experience:{experience}
Difficulty:{difficulty}
Return ONLY a numbered list.
Example:
1.Question 1
2.Question 2
3.Question 3
"""