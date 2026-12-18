"""Optional Gmail API sender. Requires local credentials.json; never commit it."""
from pathlib import Path
from email.message import EmailMessage
import base64
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from config import GMAIL_RECIPIENTS, GMAIL_CREDENTIALS_FILE, GMAIL_TOKEN_FILE

SCOPES = ["https://www.googleapis.com/auth/gmail.send"]

def send_report(pdf_path: str | Path, subject="FIFA 2026 Daily AI Analysis Report"):
    creds = None
    token_path = Path(GMAIL_TOKEN_FILE)
    if token_path.exists():
        creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(GMAIL_CREDENTIALS_FILE, SCOPES)
            creds = flow.run_local_server(port=0)
        token_path.write_text(creds.to_json(), encoding="utf-8")

    message = EmailMessage()
    message["To"] = ", ".join(GMAIL_RECIPIENTS)
    message["Subject"] = subject
    message.set_content("Hello,\n\nAttached is the FIFA World Cup 2026 AI Analysis Report.\n\nRegards,\nFIFA AI Agent")
    data = Path(pdf_path).read_bytes()
    message.add_attachment(data, maintype="application", subtype="pdf", filename=Path(pdf_path).name)
    encoded = base64.urlsafe_b64encode(message.as_bytes()).decode()
    service = build("gmail", "v1", credentials=creds)
    return service.users().messages().send(userId="me", body={"raw": encoded}).execute()
