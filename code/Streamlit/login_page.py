import streamlit as st
import pandas as pd
from streamlit_ace import st_ace  # For code editor

# ---------- SETUP AND CUSTOM STYLING ----------
st.set_page_config(page_title="Recruitment Dashboard", layout="wide")

# Custom CSS for a cleaner look (You can expand or adjust as needed)
st.markdown(
    """
    <style>
        /* General background color */
        body {
            background-color: #f0f8ff;
        }
        .stApp {
            background-color: #ffffff; /* White background for the main app area */
            padding: 20px;
        }
        
        /* Titles and headings */
        .title-text {
            color: #004080;
            font-size: 36px;
            font-weight: bold;
        }
        .sub-header {
            color: #0059b3;
            font-size: 24px;
        }

        /* Hide the default Streamlit hamburger menu and footer */
        .css-1aumxhk {
            display: none;
        }
        footer {
            visibility: hidden;
        }

        /* Tabs styling (optional) */
        div[data-baseweb="tab-list"] button {
            font-size: 1rem;
            padding: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------- SESSION STATE CHECKS ----------
# We will store login status and user role in session_state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.user_role = None

# ---------- LOGIN FUNCTION ----------
def login():
    """Simple login page with user & password text fields."""
    st.markdown("<h2 class='title-text'>Login</h2>", unsafe_allow_html=True)
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        # NOTE: Replace this with real authentication (database or API check).
        if username == "manager" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.user_role = "manager"
        elif username == "candidate" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.user_role = "candidate"
        else:
            st.error("Invalid username or password.")

# ---------- MANAGER DASHBOARD ----------
def hiring_manager_dashboard():
    st.markdown("<p class='sub-header'>Hiring Manager Dashboard</p>", unsafe_allow_html=True)
    st.write("Here you can view candidate applications, manage job postings, and track hiring progress.")
    
    df = pd.DataFrame({
        "Candidate Name": ["Alice", "Bob", "Charlie"],
        "Job Applied": ["Data Scientist", "Software Engineer", "Analyst"],
        "Status": ["Under Review", "Shortlisted", "Rejected"]
    })
    st.table(df)

    # Approve/Reject Buttons
    st.button("Approve Candidate")
    st.button("Reject Candidate")

# ---------- CANDIDATE PORTAL ----------
def candidate_portal():
    st.markdown("<p class='sub-header'>Candidate Portal</p>", unsafe_allow_html=True)
    st.write("Welcome! Here you can check your application status, update your resume, and browse jobs.")
    
    # Upload Resume
    st.file_uploader("Upload your resume", type=["pdf", "docx"])
    
    # Application Status
    st.selectbox("Select your job application", ["Data Scientist", "Software Engineer", "Analyst"])
    st.progress(75)

    st.write("---")
    st.markdown("## Coding Questions")

    # For simplicity, we’ll define 5 sample LeetCode-style questions.
    questions = [
        "Two Sum",
        "Reverse Integer",
        "Longest Common Prefix",
        "Valid Parentheses",
        "Merge Two Sorted Lists"
    ]

    # Create a tab for each question
    question_tabs = st.tabs([f"Question {i+1}" for i in range(len(questions))])

    for i, tab in enumerate(question_tabs):
        with tab:
            st.write(f"**{questions[i]}**")
            st.write("Attempt your solution below in any language (here we show a Python editor):")
            
            # Code editor (using streamlit_ace)
            code = st_ace(
                language="python", 
                theme="monokai", 
                height=200, 
                key=f"code_editor_{i}"  # unique key for each editor
            )

            # Run code button
            if st.button(f"Run Code for Q{i+1}"):
                try:
                    exec(code)
                    st.success("Code executed successfully!")
                except Exception as e:
                    st.error(f"Error: {e}")

# ---------- MAIN APP LOGIC ----------
def main():
    # If not logged in, show login page
    if not st.session_state.logged_in:
        login()
    else:
        # Once logged in, show tabs for Manager or Candidate
        st.markdown("<p class='title-text'>DOODLE - Recruitment System</p>", unsafe_allow_html=True)
        
        # We’ll use Streamlit’s built-in tab system at the top
        tab_manager, tab_candidate = st.tabs(["Hiring Manager", "Candidate"])

        with tab_manager:
            if st.session_state.user_role == "manager":
                hiring_manager_dashboard()
            else:
                st.warning("You do not have permission to view this page (only for Hiring Managers).")

        with tab_candidate:
            if st.session_state.user_role == "candidate":
                candidate_portal()
            else:
                st.warning("You do not have permission to view this page (only for Candidates).")


if __name__ == "__main__":
    main()