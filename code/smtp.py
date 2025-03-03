import smtplib
import pandas as pd
import utilities
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Email credentials (Use environment variables or a secure vault for security)
SENDER_EMAIL = "doodlehushhush@outlook.com"
SENDER_PASSWORD = "Assv@1234"  # Use App Password if using Gmail

# Streamlit website link
streamlit_link = "https://www.netflix.com"

# Candidate login details
candidates = {
    "candidate1@example.com": {"username": "candidate1", "password": "test123"},
    "candidate2@example.com": {"username": "candidate2", "password": "test456"},
}

def send_email(to_email, username, password):
    try:
        # Set up email message
        msg = MIMEMultipart()
        msg["From"] = SENDER_EMAIL
        msg["To"] = to_email
        msg["Subject"] = "Your Coding Test Login Details"

        # Email body
        body = f"""
        Hello,

        You have been invited to take the coding test. Here are your login details:

        🔹 **Username:** {username}
        🔹 **Password:** {password}

        Click the link below to start your coding test:
        👉 {streamlit_link}

        Best of luck!
        """
        msg.attach(MIMEText(body, "plain"))

        # Connect to the email server and send
        with smtplib.SMTP("smtp.outlook.com", 587) as server:
            server.starttls()  # Secure connection
            server.login(SENDER_EMAIL, SENDER_PASSWORD)
            server.sendmail(SENDER_EMAIL, to_email, msg.as_string())

        print(f"Email sent to {to_email}")

    except Exception as e:
        print(f"Failed to send email to {to_email}: {e}")

# Send emails to all candidates
c_df = pd.read_sql_query("SELECT * FROM CANDIDATE_CREDENTIALS", utilities.con)[:-1]
for i in range(len(c_df)):
    print(f'sending email to {c_df.iloc[i][1]}')
    send_email(c_df.iloc[i][1], c_df.iloc[i][2], c_df.iloc[i][3])
