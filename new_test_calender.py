import os.path
import datetime
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# Full access scope
SCOPES = ['https://www.googleapis.com/auth/calendar']


def create_event(service):
    event = {
        'summary': 'Meeting on 20 Feb 2026',
        'description': 'Created using Python Google Calendar API',
        'start': {
            'dateTime': '2026-02-20T10:00:00+05:30',
            'timeZone': 'Asia/Kolkata',
        },
        'end': {
            'dateTime': '2026-02-20T11:00:00+05:30',
            'timeZone': 'Asia/Kolkata',
        },
    }

    event = service.events().insert(
        calendarId='primary',
        body=event
    ).execute()

    print("✅ Event created successfully!")
    print("Event Link:", event.get("htmlLink"))


def main():
    creds = None

    # Load existing token if available
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If no valid credentials, start login flow
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json',
                SCOPES
            )

            # FINAL CORRECT METHOD
            creds = flow.run_local_server(port=0)

        # Save token automatically
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    print("✅ Authentication successful!")
    print("token.json generated successfully.")

    # OPTIONAL: test by listing events
    service = build('calendar', 'v3', credentials=creds)

    now = datetime.datetime.utcnow().isoformat() + 'Z'
    events_result = service.events().list(
        calendarId='primary',
        timeMin=now,
        maxResults=5,
        singleEvents=True,
        orderBy='startTime'
    ).execute()

    events = events_result.get('items', [])

    if not events:
        print("No upcoming events found.")
    else:
        print("\nUpcoming events:")
        for event in events:
            start = event['start'].get('dateTime', event['start'].get('date'))
            print(start, "-", event.get('summary', 'No Title'))

if __name__ == '__main__':
    # main()

    # Load existing token
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    print(creds,'\n\n creds')
    service = build('calendar', 'v3', credentials=creds)

    create_event(service)
