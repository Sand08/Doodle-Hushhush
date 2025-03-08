import streamlit as st
from streamlit_ace import st_ace
import requests
from storage import load_solutions, save_solutions
import utilities
import pandas as pd
import os
import random
import email_sender

# JDoodle API configuration
JDoodle_URL = "https://api.jdoodle.com/v1/execute"
CLIENT_ID = "592e45912d3c19c8833defbb32436893"         # Replace with your JDoodle client ID
CLIENT_SECRET = "20ad1bb5cc8e8dd6ea297253f5a22adb53300132b1a566637edc0a04bb17bca2" # Replace with your JDoodle client secret

# Logout button
if st.button("Logout", key="logout_candidate"):
    st.session_state.logged_in = False
    st.session_state.user_role = None
    st.session_state.username = None
    st.session_state.tries=0
    st.session_state.questions = False
    st.experimental_set_query_params = {}  # Clear query parameters (or use st.stop())
    st.stop()

# Ensure only a logged-in candidate can access
if not st.session_state.get("logged_in") or st.session_state.get("user_role") != "candidate":
    st.warning("Access denied. Please login as a candidate.")
    st.stop()
# if st.session_state.final == True:
#     st.warning("You've already submitted your answers")
    

# Get current username (e.g., "alice", "bob", "charlie")
username = st.session_state.get("username", "unknown")
 
# Define the questions (you can update these as needed)
# questions = {
#     "Question 1": "Given an array of integers nums and an integer target, return indices of the two numbers that add up to target.",
#     "Question 2": "Given a signed 32-bit integer x, return x with its digits reversed. If reversing x causes the value to go outside the signed 32-bit integer range, then return 0.",
#     "Question 3": "Write a function to find the longest common prefix string amongst an array of strings."
# }


if st.session_state.questions== False:

    qlist = random.sample(os.listdir("questionss"),3)
    for i in range(1,len(qlist)+1):
        st.session_state.questionsList[f"Questions {i}"] = qlist[i-1]
    st.session_state.questions = True

# Create a tab for each question
tabs = st.tabs(list(st.session_state.questionsList.keys()))
for i, question in enumerate(st.session_state.questionsList.keys()):
    with tabs[i]:
        #st.write(f"**Problem Statement:** {questions[question]}")
        raw_html = f"questionss/{st.session_state.questionsList[question]}" 
        with open(raw_html, "r") as f:
            st.markdown(f.read(), unsafe_allow_html=True)
        # Load any previously saved code for this candidate and question
        all_solutions = load_solutions()
        user_solutions = all_solutions.get(username, {})
        existing_code = user_solutions.get(question, "")
        
        # Show the Ace editor, pre-populated with any existing code
        code = st_ace(
            language="python",
            theme="monokai",
            height=200,
            key=f"ace_{username}_{question}",
            value=existing_code
        )
        
        # Create two columns: one for "Run Code" and one for "Submit"
        col1, col2 = st.columns(2)
        
        # --- Run Code using JDoodle ---
        with col1:
            if st.button(f"Run Code for {question}", key=f"run_{question}"):
                if code.strip() == "":
                    st.warning("Please enter some code before running.")
                else:
                    payload = {
                        "script": code,
                        "language": "python3",
                        "versionIndex": "3",  # Adjust as needed
                        "clientId": CLIENT_ID,
                        "clientSecret": CLIENT_SECRET
                    }
                    try:
                        response = requests.post(JDoodle_URL, json=payload)
                        if response.status_code == 200:
                            result = response.json()
                            output = result.get("output", "No output received.")
                            st.markdown("### Output:")
                            st.code(output, language="python")
                        else:
                            st.error(f"Error: Received status code {response.status_code}")
                            st.write(response.text)
                    except Exception as e:
                        st.error("An error occurred while communicating with the JDoodle API.")
                        st.exception(e)
        
        # --- Submit Code to Save for Manager ---
        with col2:
            if st.button(f"Submit {question}", key=f"submit_{question}"):
                # Debug: show captured code
                st.write("Captured code:", code)
                
                # Reload the solutions to avoid overwriting others
                all_solutions = load_solutions()
                if username not in all_solutions:
                    all_solutions[username] = {}
                all_solutions[username][question] = code
                save_solutions(all_solutions)
                st.success(f"Solution for {question} saved!")
    
if st.button("Final Submit"):
    # st.session_state.final = True
    st.session_state.questions = False
    ES = email_sender.email_sender()
    body = """Greetings,
    
    Thank you for attempting our Doodle Coding Challenge!
    We have recieved your submission and will get back to you as soon as possible.
    
    
    Yours sincerely,
    Doodle Inc."""
    subject = "Thank you for submitting your code"

    hbody = f"""Greetings Hiring Manager,
    
    You have a new code submission waiting to be evaluated... 
    Please view the Doodle Recruitment Portal to evaluate the code.


    Yours sincerely,
    Doodle Inc.
    """
    hsubject = "New Code Submission" 
    USERS = pd.read_sql_query("SELECT * FROM CANDIDATE_CREDENTIALS", utilities.con)
    to_email = USERS.loc[USERS['USERNAME'] == username, 'EMAIL_ID'].values
    ES.send_email(to_email,subject,body)
    ES.send_email("sandeep.sharmatopper@gmail.com",hsubject,hbody)
    USERS["FINAL_SUBMIT"] = USERS["FINAL_SUBMIT"].astype(int)
    USERS.loc[USERS["USERNAME"] == username, "FINAL_SUBMIT"] = True
    USERS.to_sql("CANDIDATE_CREDENTIALS", utilities.con, if_exists="replace", index=False)
    st.success("Final submission recorded and confirmation E-mail sent. Good luck!")
    st.stop()