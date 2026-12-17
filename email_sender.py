
import smtplib
import csv
import os
import logging
from email.message import EmailMessage
import time

# Gmail credentials
SENDER_EMAIL = os.getenv("GMAIL_ADDRESS")
APP_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")

# Logging setup
logging.basicConfig(
    filename="email_log.txt",
    level=logging.INFO
)

# Read CSV
def read_emails():
    with open("recipients.csv", "r") as file:
        reader = csv.DictReader(file)
        return list(reader)

# Send email
def send_email(name, receiver):

    msg = EmailMessage()
    msg["Subject"] = "Internship Report"
    msg["From"] = SENDER_EMAIL
    msg["To"] = receiver

    msg.set_content(
        f"Hello {name},\n\nPlease find your report attached.\n\nThank You!"
    )

    # Add attachment
    with open("report.pdf", "rb") as file:
        msg.add_attachment(
            file.read(),
            maintype="application",
            subtype="pdf",
            filename="report.pdf"
        )

    # Retry logic
    for attempt in range(3):
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login(SENDER_EMAIL, APP_PASSWORD)
                server.send_message(msg)

            print("Email sent:", receiver)
            logging.info("SUCCESS: %s", receiver)
            return True

        except Exception as e:
            print("Retry:", attempt + 1, e)
            logging.error("FAILED: %s - %s", receiver, e)
            time.sleep(2)

    return False


# Main program
def main():

    if not SENDER_EMAIL or not APP_PASSWORD:
        print("Set GMAIL_ADDRESS and GMAIL_APP_PASSWORD first.")
        return

    emails = read_emails()

    for person in emails:
        send_email(person["name"], person["email"])


if __name__ == "__main__":
    main()
