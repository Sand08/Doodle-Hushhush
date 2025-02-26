import streamlit as st

# --- COLOR PALETTE & STYLING ---
PRIMARY_COLOR = "#3E7DD8"     # A nice blue
SECONDARY_COLOR = "#F2F6FF"   # Light background
TEXT_COLOR = "#1E1E1E"        # Dark text
TITLE_COLOR = "#264653"       # Another deep hue for titles

def apply_custom_css():
    """
    Apply custom CSS styling to the entire app.
    """
    st.markdown(
        f"""
        <style>
        /* Overall App Background */
        .stApp {{
            background-color: {SECONDARY_COLOR};
            color: {TEXT_COLOR};
        }}

        /* Main Titles */
        .main-title {{
            color: {PRIMARY_COLOR};
            font-weight: bold;
            font-size: 2.2rem;
            margin-bottom: 0.5rem;
        }}

        /* Sub Titles */
        .sub-title {{
            color: {TITLE_COLOR};
            font-size: 1.3rem;
            margin-bottom: 1rem;
        }}

        /* Hide the default Streamlit hamburger menu */
        .css-1aumxhk {{
            display: none;
        }}
        /* Hide the Streamlit footer */
        footer {{
            visibility: hidden;
        }}

        /* Tabs styling (if you use st.tabs somewhere) */
        div[data-baseweb="tab-list"] button {{
            font-size: 1rem;
            padding: 0.5rem 1rem;
            color: {TEXT_COLOR};
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# --- SESSION STATE SETUP ---
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_role" not in st.session_state:
    st.session_state.user_role = None

# --- LOGIN LOGIC ---
def show_login_page():
    """
    Simple login page for demonstration.
    Replace with your real authentication if needed.
    """
    st.markdown("<h1 class='main-title'>Recruitment System Login</h1>", unsafe_allow_html=True)
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        # Example: Hard-coded credentials
        if username == "manager" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.user_role = "manager"
            st.success("Logged in as Hiring Manager!")
            st.rerun()  # Force re-run so the new session state is applied

        elif username == "candidate" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.user_role = "candidate"
            st.success("Logged in as Candidate!")
            st.rerun()  # Force re-run

        else:
            st.error("Invalid username or password.")

def show_logout_button():
    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.user_role = None
        # Re-run so we go back to the login page
        st.rerun()

# --- MAIN APP ---
def main():
    # Apply custom CSS
    apply_custom_css()

    # If not logged in, show the login page
    if not st.session_state.logged_in:
        show_login_page()
    else:
        # Once logged in, show a logout button at the top (optional)
        st.sidebar.write(f"**Logged in as:** {st.session_state.user_role}")
        show_logout_button()
        
        # Let Streamlit handle the "pages" from the pages/ folder automatically
        # You can keep your Candidate and Manager scripts in `pages/`.
        #
        # Or, if you do not want the default multi-page experience, 
        # you could manually call them here with a selectbox in the sidebar.
        #
        # For demonstration, let's just show some welcome text:
        st.markdown("<h2 class='sub-title'>Welcome to the Recruitment System</h2>", unsafe_allow_html=True)
        st.write("Use the sidebar to navigate to the Hiring Manager or Candidate page.")

if __name__ == "__main__":
    main()