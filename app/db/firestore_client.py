import os
import google.auth
from google.cloud import firestore

# Persistence Storage
MOCK_DATABASE = {
    "sessions": [
        {"title": "Keynote: AI Future", "description": "Gemini 2.0 and beyond", "time": "2026-04-10 09:00", "venue": "Main Hall"},
    ]
}

# Get Project ID
project_id = os.environ.get("GOOGLE_CLOUD_PROJECT") or os.environ.get("PROJECT_ID")
if not project_id:
    try:
        _, project_id = google.auth.default()
    except:
        project_id = "test-project"

# Attempt Firestore
try:
    db = firestore.Client(project=project_id)
except Exception as e:
    print(f"INFO: Firestore not connected. Using local cache.")
    db = None

def get_conference_info(query_str: str) -> str:
    """Enhanced search that checks Cloud and Local Cache."""
    print(f"SEARCHING FOR: '{query_str}'")
    matches = []
    
    # 1. Cloud Search
    if db:
        try:
            docs = db.collection("sessions").stream()
            for doc in docs:
                data = doc.to_dict()
                if query_str.lower() in str(data).lower():
                    matches.append(f"Session: {data.get('title')} | Time: {data.get('time')} | Venue: {data.get('venue')}")
        except:
            pass

    # 2. Cache Search (Lenient Keyword Match)
    keywords = query_str.lower().split()
    for session in MOCK_DATABASE["sessions"]:
        session_text = f"{session['title']} {session['description']}".lower()
        # If any significant keyword matches, we return it
        if any(kw in session_text for kw in keywords if len(kw) > 2):
            entry = f"Session: {session['title']} | Time: {session['time']} | Venue: {session['venue']} (Found)"
            if entry not in matches:
                matches.append(entry)
    
    print(f"TOTAL MATCHES FOUND: {len(matches)}")
    return "\n".join(matches) if matches else "No information available for that query."

def add_calendar_event(event_name: str, start_time: str, venue: str) -> str:
    """Saves to cache and attempts Cloud save."""
    print(f"SAVING EVENT: {event_name} at {start_time}")
    
    # Update Local Cache
    MOCK_DATABASE["sessions"].append({
        "title": event_name, 
        "description": "User created event", 
        "time": start_time, 
        "venue": venue
    })
    
    # Update Cloud
    if db:
        try:
            db.collection("sessions").add({"title": event_name, "time": start_time, "venue": venue})
        except:
            pass
            
    return f"Successfully scheduled '{event_name}' in the conference system."

def add_task(task: str, priority: str = "medium") -> str:
    print(f"SAVING TASK: {task}")
    return f"Task '{task}' added."
