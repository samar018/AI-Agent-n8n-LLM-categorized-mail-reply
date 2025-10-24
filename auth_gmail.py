# auth_gmail.py
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Scope to allow sending and modifying messages
SCOPES = ["https://www.googleapis.com/auth/gmail.modify"]

flow = InstalledAppFlow.from_client_secrets_file("credentials.json", SCOPES)
creds = flow.run_local_server(port=0)

# Save the credentials for the app to use later
with open("token.json", "w") as token_file:
    token_file.write(creds.to_json())

print("✅ token.json created")
