import os.path
from datetime import datetime, timezone
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/calendar']


# =========================
# AUTHENTICATION FUNCTION
# =========================
def authenticate():
    creds = None

    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)

    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json',
                SCOPES
            )
            creds = flow.run_local_server(port=0)

        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return build('calendar', 'v3', credentials=creds)


# =========================
# CREATE EVENT
# =========================
def create_event(service):
    event = {
        'summary': 'Sample Event - 20 Feb 2026',
        'description': 'Created using CRUD example',
        'start': {
            'dateTime': '2026-02-20T10:00:00+05:30',
            'timeZone': 'Asia/Kolkata',
        },
        'end': {
            'dateTime': '2026-02-20T11:00:00+05:30',
            'timeZone': 'Asia/Kolkata',
        },
    }

    created_event = service.events().insert(
        calendarId='primary',
        body=event
    ).execute()

    print("✅ Event Created")
    print("Event ID:", created_event['id'])
    return created_event['id']


# =========================
# READ EVENTS
# =========================
def list_events(service):
    now = datetime.now(timezone.utc).isoformat()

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

    print("\n📅 Upcoming Events:")
    for event in events:
        start = event['start'].get('dateTime', event['start'].get('date'))
        print(start, "-", event.get('summary', 'No Title'))


# =========================
# UPDATE EVENT
# =========================
def update_event(service, event_id):
    event = service.events().get(
        calendarId='primary',
        eventId=event_id
    ).execute()

    event['summary'] = 'Updated Event Title'

    updated_event = service.events().update(
        calendarId='primary',
        eventId=event_id,
        body=event
    ).execute()

    print("✏ Event Updated:", updated_event['summary'])


# =========================
# DELETE EVENT
# =========================
def delete_event(service, event_id):
    service.events().delete(
        calendarId='primary',
        eventId=event_id
    ).execute()

    print("❌ Event Deleted")


# =========================
# MAIN
# =========================
if __name__ == '__main__':
    service = authenticate()

    # CREATE
    # event_id = create_event(service)
    # event_id="1e0jqe2h9njslhpamoi85v1mio"


    # print("event_id--->>",event_id)
    # event_id--->> 1e0jqe2h9njslhpamoi85v1mio




    # # READ
    list_events(service)

    # # UPDATE
    # update_event(service, event_id)

    # # DELETE
    # delete_event(service, event_id)
