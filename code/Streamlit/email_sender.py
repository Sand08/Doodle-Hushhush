import os
import smtplib
import pandas as pd


  # Use App Password if using Gmail


class email_sender:
    def __init__(self, host="smtp.gmail.com", port=587, from_email=os.getenv("SENDER_EMAIL"), password=os.getenv("SENDER_APP_PASSWORD")):
        """
        Initializes the EmailSender class with SMTP server details.
        
        Parameters:
        - host (str): SMTP server (default: "smtp.gmail.com").
        - port (int): SMTP port (default: 587 for TLS).
        - from_email (str): Sender's email address.
        - password (str): Sender's email password (or App Password if using Gmail with 2FA).
        """
        self.host = host
        self.port = port
        self.from_email = from_email
        self.password = password

    def send_email(self, to_email, subject, body):
        """
        Sends an email using the initialized SMTP settings.
        
        Parameters:
        - to_email (str or list): Recipient email address(es).
        - subject (str): Email subject.
        - body (str): Email body.
        """
        message = f"Subject: {subject}\n\n{body}"
        
        try:
            smtp = smtplib.SMTP(self.host, self.port)
            smtp.ehlo()
            smtp.starttls()
            smtp.login(self.from_email, self.password)
            smtp.sendmail(self.from_email, to_email, message)
            print(f"Email sent to {to_email} successfully!")
        except smtplib.SMTPAuthenticationError as err:
            print("Authentication Error:", err)
        except Exception as err:
            print("Error:", err)
        finally:
            smtp.quit()

