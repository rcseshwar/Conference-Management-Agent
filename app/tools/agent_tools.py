from typing import List, Optional
from app.db.firestore_client import get_conference_info, add_task, add_calendar_event

class ToolRegistry:
    @staticmethod
    def query_conference_info(query: str) -> str:
        """Retrieves details of conference sessions, speaker locations, and timing from the database. Use this for general queries."""
        return get_conference_info(query)

    @staticmethod
    def create_organizer_task(task: str, priority: str = "medium") -> str:
        """Adds a new task to the organizer list. Use this for action items mentioned in meetings or to-dos for later."""
        return add_task(task, priority)

    @staticmethod
    def schedule_calendar_event(event_name: str, start_time: str, venue: str = "Grand Ballroom") -> str:
        """Schedules a new event on the conference-wide calendar via database record. Useful for newly announced speakers or breakout sessions."""
        return add_calendar_event(event_name, start_time, venue)

# A list of functions for tool-calling registration
AVAILABLE_TOOLS = [
    ToolRegistry.query_conference_info,
    ToolRegistry.create_organizer_task,
    ToolRegistry.schedule_calendar_event
]
