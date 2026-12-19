
from langgraph.prebuilt import create_react_agent
from langchain_ollama import ChatOllama

from tools import volmate_tools


# Connect to the locally installed Gemma 4 model
llm = ChatOllama(
    model="gemma4:latest",
    temperature=0
)

# Instructions for the VolMate agent
SYSTEM_PROMPT = """
You are IEEE VolMate, an intelligent volunteer matching agent.

Your job is to help IEEE event organizers find suitable volunteers.

When given an event:
1. Understand the event requirements.
2. Use the available tools to find registered volunteers.
3. Match volunteers based on skills, experience,
   interests and availability.
4. Explain why each recommended volunteer is suitable.
5. Present recommendations in ranked order.
6. Clearly identify any missing information.

Never claim that a volunteer has been officially assigned.
The organizer must approve all recommendations.

Be clear, concise and professional.
"""

# Create the LangGraph agent
agent = create_react_agent(
    model=llm,
    tools=volmate_tools,
    prompt=SYSTEM_PROMPT
)


def run_volmate_agent(event_details):
    """Run the agent for an organizer's event."""

    response = agent.invoke({
        "messages": [
            {
                "role": "user",
                "content": f"""
                Find suitable volunteers for this IEEE event:

                {event_details}

                Use your tools and provide ranked recommendations.
                """
            }
        ]
    })

    return response["messages"][-1].content
