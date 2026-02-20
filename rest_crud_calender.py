import json
import requests
from datetime import datetime, timezone

# Load your token from token.json
with open("token.json") as f:
    token_data = json.load(f)

ACCESS_TOKEN = token_data["token"]

print("acces-token: ", ACCESS_TOKEN)

HEADERS = {
    "Authorization": f"Bearer {ACCESS_TOKEN}",
    "Content-Type": "application/json",
}

BASE_URL = "https://www.googleapis.com/calendar/v3/calendars/primary/events"


# ---------------- CREATE EVENT ----------------
def create_event():
    event = {
        "summary": "Sample Event - 20 Feb 2026",
        "description": "Created using REST API",
        "start": {"dateTime": "2026-02-20T10:00:00+05:30", "timeZone": "Asia/Kolkata"},
        "end": {"dateTime": "2026-02-20T11:00:00+05:30", "timeZone": "Asia/Kolkata"},
    }
    resp = requests.post(BASE_URL, headers=HEADERS, json=event)
    if resp.status_code == 200 or resp.status_code == 201:
        data = resp.json()
        print("✅ Event Created:", data["id"])
        return data["id"]
    else:
        print("Error:", resp.status_code, resp.text)


# ---------------- READ EVENTS ----------------
def list_events():
    now = datetime.now(timezone.utc).isoformat()
    params = {"timeMin": now, "maxResults": 10, "singleEvents": True, "orderBy": "startTime"}
    resp = requests.get(BASE_URL, headers=HEADERS, params=params)
    if resp.status_code == 200:
        events = resp.json().get("items", [])
        if not events:
            print("No upcoming events found.")
            return
        print("\n📅 Upcoming Events:")
        for e in events:
            start = e["start"].get("dateTime", e["start"].get("date"))
            print(start, "-", e.get("summary", "No Title"))
    else:
        print("Error:", resp.status_code, resp.text)


# ---------------- UPDATE EVENT ----------------
def update_event(event_id):
    event = {
        "summary": "Updated Event Title",
        "start": {"dateTime": "2026-02-20T10:30:00+05:30", "timeZone": "Asia/Kolkata"},
        "end": {"dateTime": "2026-02-20T11:30:00+05:30", "timeZone": "Asia/Kolkata"},
    }
    resp = requests.put(f"{BASE_URL}/{event_id}", headers=HEADERS, json=event)
    if resp.status_code == 200:
        print("✏ Event Updated:", event_id)
    else:
        print("Error:", resp.status_code, resp.text)


# ---------------- DELETE EVENT ----------------
def delete_event(event_id):
    resp = requests.delete(f"{BASE_URL}/{event_id}", headers=HEADERS)
    if resp.status_code == 204:
        print("❌ Event Deleted:", event_id)
    else:
        print("Error:", resp.status_code, resp.text)


# ========================= MAIN =========================
if __name__ == "__main__":
    # CREATE
    event_id = create_event()

    # Example: use existing event ID
    event_id = "1e0jqe2h9njslhpamoi85v1mio"

    # READ
    list_events()

    # UPDATE
    # update_event(event_id)

    # DELETE
    # delete_event(event_id)
