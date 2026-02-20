import os.path
import datetime
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

# Full access to calendar
SCOPES = ['https://www.googleapis.com/auth/calendar']


def main():
    creds = None

    # Load token if exists
    # if os.path.exists('token.json'):
    #     creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    # If no valid token, login
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)

        # Save new token
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    # Build calendar service
    service = build('calendar', 'v3', credentials=creds)

    # Get upcoming 10 events
    now = datetime.datetime.utcnow().isoformat() + 'Z'
    events_result = service.events().list(
        calendarId='primary',
        timeMin=now,
        maxResults=10,
        singleEvents=True,
        orderBy='startTime'
    ).execute()

    events = events_result.get('items', [])

    if not events:
        print("No upcoming events found.")
        return

    print("Upcoming events:")
    for event in events:
        start = event['start'].get('dateTime', event['start'].get('date'))
        print(start, "-", event.get('summary', 'No Title'))


if __name__ == '__main__':
    main()
