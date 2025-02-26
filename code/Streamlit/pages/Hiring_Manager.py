import streamlit as st
import pandas as pd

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

def show_hiring_manager_page():
    """
    Hiring Manager dashboard page.
    Checks if the user is a manager, otherwise displays a warning.
    """
    if not st.session_state.get("logged_in"):
        st.warning("Please login first.")
        return
    if st.session_state.get("user_role") != "manager":
        st.warning("You do not have permission to view this page (only for Hiring Managers).")
        return

    st.markdown("<h1 class='main-title'>Hiring Manager Dashboard</h1>", unsafe_allow_html=True)
    st.write("Here you can view candidate applications, manage job postings, and track hiring progress.")

    df = pd.DataFrame({
        "Candidate Name": ["Alice", "Bob", "Charlie"],
        "Job Applied": ["Data Scientist", "Software Engineer", "Analyst"],
        "Status": ["Under Review", "Shortlisted", "Rejected"]
    })
    st.table(df)

    st.button("Approve Candidate")
    st.button("Reject Candidate")

def main():
    apply_custom_css()
    show_hiring_manager_page()

if __name__ == "__main__":
    main()