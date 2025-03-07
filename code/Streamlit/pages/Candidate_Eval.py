import streamlit as st
import pandas as pd
from storage import load_solutions
import json
import os
import email_sender as es
import utilities
from streamlit_extras.switch_page_button import switch_page

# Logout button
if st.button("Logout", key="logout_manager"):
    st.session_state.logged_in = False
    st.session_state.user_role = None
    st.session_state.username = None
    st.session_state.tries=0
    st.experimental_set_query_params = {}
    st.stop()

# Ensure only a logged-in manager can access
if not st.session_state.get("logged_in") or st.session_state.get("user_role") != "manager":
    st.warning("Access denied. Please login as a hiring manager.")
    st.stop()

st.markdown("<h1 class='main-title'>Candidate Evaluation</h1>", unsafe_allow_html=True)
st.write("Review candidate code and approve or reject them.")

USERS = pd.read_sql_query("SELECT * FROM CANDIDATE_CREDENTIALS", utilities.con)
ES = es.email_sender()
def makesolutions(candidate_username,value):
    file_name = f"code_solutions/{candidate_username}_solutions.json"
    with open(file_name, "w") as f:
            json.dump(value, f,indent=2)

all_solutions = load_solutions()
if not all_solutions:
    st.info("No submissions found.")
else:
    # We'll gather them in a list of rows: (Candidate, Question, Solution)
    
    content = []
    for candidate_username, solutions_dict in all_solutions.items():
        rows = {}
        sols = {}
        for question, code in solutions_dict.items():
            sols[question]={
                "Solution": code
            }
        rows[candidate_username] = sols
        makesolutions(candidate_username,rows)
        
    if os.listdir("code_solutions"):
        for index,file in enumerate(os.listdir("code_solutions")):
                    # Read file contents
            with open("code_solutions/"+file, "r") as f:
                file_data = json.load(f)

            json_data = json.dumps(file_data, indent=2)
            st.markdown(f"<h3 class='main-title'>Candidate {index+1}: Solutions</h3>", unsafe_allow_html=True)
            matching_user = USERS[USERS["USERNAME"] == file[:-15]]
            to_email = matching_user["EMAIL_ID"].values[0]
            col1,col2,col3 = st.columns(3)
            with col1:
                st.download_button("Download", data=json_data,key=f'{file}_codes')
            with col2:
                if st.button("Approve Candidate",key=f'{file}_approve'):
                    
                    subject = "Your Recruitment Status"
                    body = """Hallo again,\nWe are thrilled to welcome you to Doodle, a multimillion-euro company!\nCongratulations on being selected—we are excited to have you on board.\nFurther details regarding the next steps will be shared soon. \nStay tuned, and get ready to embark on this exciting journey with us!\n\n\nYours faithfully,\nDoodle Inc."""
                    ES.send_email(to_email,subject,body)
                    st.success("Approved")

            with col3:
                if st.button("Reject Candidate",key=f'{file}_reject'):
                    subject = "Your Recruitment Status"
                    body = """Greetings,\nThank you for your interest in our company Doodle.\nAfter careful consideration, we have chosen to move forward with another candidate.\nWe appreciate your time and effort and encourage you to apply for future opportunities with us.\n\n\nYours faithfully,\nDoodle Inc."""
                    ES.send_email(to_email,subject,body)
                    st.error("Rejected")
            st.markdown("----------------------------")
    else:
        st.info("No code solutions submitted yet.")

col1,col2,col3 = st.columns(3)
with col3:
        if st.button("Dashboard"):
            switch_page("Hiring_Manager")