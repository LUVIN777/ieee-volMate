
from langchain_core.tools import tool
from database import get_members, get_events
from matching import rank_volunteers


@tool
def get_all_members():
    """Retrieve all registered IEEE volunteer profiles."""
    members = get_members()

    return [
        {
            "id": member[0],
            "name": member[1],
            "branch": member[2],
            "skills": member[3],
            "interests": member[4],
            "experience": member[5],
            "availability": member[6],
            "preferred_roles": member[7]
        }
        for member in members
    ]


@tool
def get_all_events():
    """Retrieve all events created by the organizer."""
    events = get_events()

    return [
        {
            "id": event[0],
            "name": event[1],
            "description": event[2],
            "date": event[3],
            "time": event[4],
            "required_roles": event[5]
        }
        for event in events
    ]


@tool
def find_volunteers(required_skills: str,
                    required_experience: str,
                    event_interests: str,
                    event_time: str):
    """
    Find and rank IEEE volunteers based on skills,
    experience, interests and availability.
    """
    members = get_members()

    recommendations = rank_volunteers(
        members,
        required_skills,
        required_experience,
        event_interests,
        event_time
    )

    return recommendations


volmate_tools = [
    get_all_members,
    get_all_events,
    find_volunteers
]
