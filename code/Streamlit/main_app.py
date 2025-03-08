import streamlit as st
import utilities
import pandas as pd
from streamlit_extras.switch_page_button import switch_page
import time
from datetime import datetime
st.set_page_config(page_title="Recruitment System", layout="wide", initial_sidebar_state="collapsed")

# Basic styling / color scheme
PRIMARY_COLOR   = "#0A3D62"
SECONDARY_COLOR = "#F4F6F8"
TEXT_COLOR      = "#212121"
TITLE_COLOR     = "#0A3D62"

def apply_custom_css():
    """
    Apply custom CSS to make the UI look nicer:
    - Light grey background
    - Hide default Streamlit menu/footer
    - Larger/bolder headings
    """
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {SECONDARY_COLOR};
            color: {TEXT_COLOR};
        }}
        .css-1aumxhk {{
            display: none;
        }}
        footer {{
            visibility: hidden;
        }}
        .main-title {{
            color: {PRIMARY_COLOR};
            font-weight: 700;
            font-size: 2.4rem;
            margin-bottom: 2rem;
        }}
        .sub-title {{
            color: {TITLE_COLOR};
            font-size: 1.4rem;
            margin-bottom: 1rem;
        }}
        input[type="text"], input[type="password"] {{
            background-color: #FFFFFF !important;
            color: #333333 !important;
            border: 1px solid #CED4DA !important;
            border-radius: 4px !important;
            padding: 0.6rem !important;
            font-size: 1rem !important;
        }}
        button[kind="primary"] {{
            background-color: {PRIMARY_COLOR} !important;
            color: #FFFFFF !important;
            border-radius: 4px !important;
            border: none !important;
            font-weight: 600 !important;
            padding: 0.6rem 1.2rem !important;
        }}
        .footer {{
                position: fixed;
                left: 0;
                bottom: 0;
                width: 100%;
                background-color: white;
                color: black;
                text-align: center; 
                }} 
        </style>
        """,
        unsafe_allow_html=True
    )


    
    st.markdown("<div class='footer'><p>copyright @ Doodle Inc. </p></div>",unsafe_allow_html=True)
 

apply_custom_css()

# Hard-coded user database: manager + 3 candidates
USERS = pd.read_sql_query("SELECT * FROM CANDIDATE_CREDENTIALS", utilities.con)
USERS["FINAL_SUBMIT"] = USERS["FINAL_SUBMIT"].astype(int)
USERS.loc[len(USERS)] = [123445,"sandeep.sharmatopper@gmail.com","manager","manager@123","manager",False,None,'No need']

tries = 0
# Session state for login
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_role" not in st.session_state:
    st.session_state.user_role = None
if "username" not in st.session_state:
    st.session_state.username = None
if "flag" not in st.session_state:
    st.session_state.flag = False
if "tries" not in st.session_state:
    st.session_state.tries = 0
if "password" not in st.session_state:  
    st.session_state.password = None
if "final" not in st.session_state:
    st.session_state.final = False
if "questions" not in st.session_state:
    st.session_state.questions = False
if "questions_list" not in st.session_state:
    st.session_state.questionsList = {}

# Set the time limit (in seconds) – 30 minutes = 1800 seconds
TIME_LIMIT = 1 * 60

def check_login(username,password):
        st.session_state.tries += 1
        print("incrementing tries",st.session_state.tries)
        if st.session_state.tries <=3:
            for i in range(len(USERS)):
                # print(USERS["INVITE_DATE"][i],"    " ,datetime.now())
                if pd.isna(USERS["INVITE_DATE"][i]):
                    USERS["INVITE_DATE"][i] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                if USERS["USERNAME"][i]== username and USERS["PASSWORD"][i] == password:
                    print(USERS["FINAL_SUBMIT"][i])
                    if (USERS["FINAL_SUBMIT"][i]== 1):
                        st.error("You have already attempted the coding challenge.")
                        return
                    elif (datetime.now()- datetime.strptime(USERS["INVITE_DATE"][i], "%Y-%m-%d %H:%M:%S")).total_seconds() > 2:
                        st.error("Your coding challenge has expired")
                        return
                    else:
                        st.session_state.logged_in = True 
                        st.session_state.user_role = USERS["ROLE"][i]
                        st.session_state.username = username  
                        st.success(f"Logged in as {st.session_state.username} ({st.session_state.user_role})")
                        st.write("Please navigate to your tab through the navigation bar on the left")
                        return 
            st.error(f"Invalid Username or Password, Tries remaining: {3-st.session_state.tries}")

            
        else:
            st.error("You have reached the maximum login attempts. Please try again later.")
            
        # Check if user is in our USERS dict
                        
def login():
    
    st.markdown("<h1 class='main-title'>let's DOODLE!</h1>", unsafe_allow_html=True)
    if st.session_state.tries >=3:
        st.error("You have reached the maximum login attempts. Please try again later.")
        return

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        check_login(username, password)
        

    if st.session_state.logged_in == True :  
        time.sleep(1)
        # Redirect based on role
        if st.session_state.user_role == "manager":
            switch_page("Hiring_Manager")
        else:
            st.session_state.questions = False
            switch_page("Candidate")

            

# If not logged in, show login page
if not st.session_state.logged_in:
        login()


    
