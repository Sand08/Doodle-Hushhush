import streamlit as st
import pandas as pd
import email_sender as es
import utilities
from datetime import datetime
from streamlit_extras.switch_page_button import switch_page
import subprocess

# Logout button
if st.button("Logout", key="logout_manager"):
    st.session_state.logged_in = False
    st.session_state.user_role = None
    st.session_state.username = None
    st.session_state.tries=0
    st.success("Logged Out")
    st.experimental_set_query_params = {}
    st.stop()
    
# Ensure only a logged-in manager can access
if not st.session_state.get("logged_in") or st.session_state.get("user_role") != "manager":
    st.warning("Access denied. Please login as a hiring manager.")
    st.stop()

st.markdown("<h1 class='main-title'>Hiring Manager Dashboard</h1>", unsafe_allow_html=True)


c1,c2,c3 = st.columns(3)

with c1:
    st.markdown("<h3 class='main-title'>Look for candidates </h3>",unsafe_allow_html=True)

with c3:
    if st.button("Search"):
        result = subprocess.run(["python", "candidate_selection.py"], capture_output=True, text=True)
        print(result.stdout)  # Display script output
        print(result.stderr)  # Display errors if any




st.markdown("\n")
st.markdown("\n")
st.markdown("\n")
st.markdown("\n")
st.markdown("\n")



df = pd.read_sql_query("SELECT * FROM CANDIDATE_CREDENTIALS", utilities.con)

ES= es.email_sender()


subject = "Invitation to Doodle Inc. Coding Challenge"
st.markdown("<h2 class='main-title'>Shorlisted Candidates </h2>",unsafe_allow_html=True)
cc1,cc2,cc3 = st.columns(3)

for candidate in df["USERID"]:
    matching_user = df[df["USERID"] == candidate]
    body = f"""Dear {matching_user["USERNAME"].values[0]},

    We are excited to invite you to participate in Doodle Inc.'s exclusive coding challenge! This challenge is designed to test your problem-solving skills and technical expertise.

    Challenge Details:
        Access Link: http://172.21.143.136:8501
        Link Expiry: The challenge link will expire in 3 days from now, so be sure to complete it before then.
    
    Login Credentials:
        Username: [{matching_user["USERNAME"].values[0]}]
        Password: [{matching_user["PASSWORD"].values[0]}]

    Please ensure you have a stable internet connection before starting. Once you begin, you will have a limited time to complete the test.

    If you have any questions, feel free to reach out. Best of luck!

    Best regards,
    Doodle Inc."""
    with cc1:
        st.markdown(f"<h4>{candidate}</h4>",unsafe_allow_html=True)
    with cc2:
        
        to_email = matching_user["EMAIL_ID"].values[0]
        if st.button("Send Invite",key=f"mail_{candidate}"):
            ES.send_email(to_email,subject,body)
            if matching_user["INVITE_DATE"].values[0]:
                st.error("Mail has already been sent")
            else:
                with cc3:
                    st.success("Sent email to candidate")
            matching_user["INVITE_DATE"]= datetime.now().strftime("%Y-%m-%d %H:%M:%S")

            df.loc[df["USERNAME"] == matching_user["USERNAME"].values[0], "INVITE_DATE"] = matching_user["INVITE_DATE"].values[0]


df.to_sql("CANDIDATE_CREDENTIALS",utilities.con,if_exists="replace",index=False)


col1,col2,col3 = st.columns(3)
with col3:
        if st.button("Evaluation page"):
            switch_page("Candidate_Eval")