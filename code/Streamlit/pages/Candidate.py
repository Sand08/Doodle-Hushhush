import streamlit as st
import pandas as pd
from streamlit_ace import st_ace

def apply_custom_css():
    st.markdown(
        """
        <style>
        .main-title {
            color: #3E7DD8;
            font-weight: bold;
            font-size: 2rem;
            margin-bottom: 0.5rem;
        }
        .sub-title {
            color: #264653;
            font-size: 1.2rem;
            margin-bottom: 1rem;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

def show_candidate_page():
    """
    Candidate portal page.
    Checks if the user is a candidate, otherwise displays a warning.
    """
    if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        return
    if st.session_state.get("user_role") != "candidate":
        st.warning("You do not have permission to view this page (only for Candidates).")
        return

    st.markdown("<h1 class='main-title'>Candidate Portal</h1>", unsafe_allow_html=True)
    st.write("Welcome! Here you can check your application status, update your resume, and browse jobs.")

    # Upload Resume
    st.file_uploader("Upload your resume", type=["pdf", "docx"])

    # Application Status
    st.selectbox("Select your job application", ["Data Scientist", "Software Engineer", "Analyst"])
    st.progress(75)

    st.write("---")
    st.markdown("<h2 class='sub-title'>Coding Questions</h2>", unsafe_allow_html=True)

    # Dropdown of questions
    questions = {
        "Two Sum": "Given an array of integers nums and an integer target, return indices of the two numbers...",
        "Reverse Integer": "Given a signed 32-bit integer x, return x with its digits reversed...",
        "Longest Common Prefix": "Write a function to find the longest common prefix string amongst an array of strings...",
        "Valid Parentheses": "Given a string s containing just the characters '(', ')', '{', '}', '[' and ']'...",
        "Merge Two Sorted Lists": "You are given the heads of two sorted linked lists..."
    }

    question_choice = st.selectbox("Choose a question:", list(questions.keys()))
    st.write(f"**Problem Statement**: {questions[question_choice]}")
    st.write("Attempt your solution below in any language. (Editor set to Python for demonstration.)")

    # Code Editor
    code = st_ace(
        language="python",
        theme="monokai",
        height=200,
        key=f"code_editor_{question_choice}"  # unique key based on question
    )

    # Run Code Button
    if st.button("Run Code"):
        if code.strip() == "":
            st.warning("Please write some code before running.")
        else:
            try:
                exec(code)
                st.success("Code executed successfully!")
            except Exception as e:
                st.error(f"Error: {e}")

def main():
    apply_custom_css()
    show_candidate_page()

if __name__ == "__main__":
    main()