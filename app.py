import streamlit as st
from prompts import generate_questions_prompt
from sarvam_client import ask_sarvam
from evaluator import evaluate_answer
def parse_questions(text):
    if not text:
        return []
    lines = text.split("\n")
    questions = []
    for line in lines:
        line = line.strip()
        if line and line[0].isdigit():
            question = line.split(".", 1)[1].strip()
            questions.append(question)
    return questions
st.set_page_config(
    page_title="AI Interview Coach",
    layout="wide"
)
st.title("🎯 AI Interview Coach")
if "questions" not in st.session_state:
    st.session_state.questions=[]
if "current_question" not in st.session_state:
    st.session_state.current_question=0
if "answers" not in st.session_state:
    st.session_state.answers=[]
role = st.selectbox(
    "Select Role",
    [
        "Machine Learning Engineer",
        "Data Scientist",
        "Computer Vision Engineer",
        "AI Engineer"
    ]
)
experience = st.selectbox(
    "Experience",
    [
        "Fresher",
        "1 Year",
        "2 Years",
        "3+ Years"
    ]
)
difficulty = st.selectbox(
    "Difficulty",
    [
        "Easy",
        "Medium",
        "Hard"
    ]
)
if st.button("Generate Questions"):
    prompt = generate_questions_prompt(
        role,
        experience,
        difficulty
    )
    with st.spinner("Generating questions..."):
        questions = ask_sarvam(prompt)
    st.session_state.questions = parse_questions(
        questions
    )
    st.session_state.current_question=0
    st.session_state.answers.clear()
if (
    "questions" in st.session_state 
    and st.session_state.current_question
    < len(st.session_state.questions)
):
    question=st.session_state.questions[
        st.session_state.current_question
    ]
    st.subheader(
        f"Question {st.session_state.current_question + 1}"
    )
    st.write(question)
    answer=st.text_area(
        "Your Answer",
        height=200
    )
    if st.button("Submit Answer"):
        if not answer.strip():
            st.warning("Please enter an answer.")
            st.stop()
        evaluation=evaluate_answer(
            question,
            answer
        )
        st.session_state.answers.append(
            {
                "question":question,
                "answer":answer,
                "evaluation":evaluation
            }
        )
        st.session_state.current_question+=1
        st.rerun()
if(
    len(st.session_state.questions)>0
    and st.session_state.current_question
    >=len(st.session_state.questions)
):
    st.success("Interview Completed!")
    st.write(
        f"Answered {len(st.session_state.answers)} questions."
    )
if "answers" in st.session_state:
    if st.checkbox("Show Saved Answers"):
        st.json(st.session_state.answers)

if st.button("Restart Interview"):
    st.session_state.clear()
    st.rerun()
if(
    len(st.session_state.questions)>0
    and st.session_state.current_question
    >=len(st.session_state.questions)
):
    technical_total=0
    communication_total=0
    completeness_total=0
    for item in st.session_state.answers:
        technical_total += item["evaluation"]["technical_score"]
        communication_total+=item["evaluation"]["communication_score"]
        completeness_total+=item["evaluation"]["completeness_score"]
    count=len(st.session_state.answers)
    technical_avg=round(
        technical_total / count,
        1
    )
    communication_avg=round(
        communication_total / count,
        1
    )
    completeness_avg=round(
        completeness_total / count,
        1
    )
    st.subheader("Interview Report")
    col1,col2,col3=st.columns(3)
    with col1:
        st.metric(
            "Technical",
            technical_avg
        )
    with col2:
        st.metric(
            "Communication",
            communication_avg
        )
    with col3:
        st.metric(
            "Completeness",
            completeness_avg
        )