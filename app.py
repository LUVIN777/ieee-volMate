
import streamlit as st
from database import (
    create_tables,
    add_member,
    get_members,
    add_event,
    get_events
)
from agent import run_volmate_agent

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="IEEE VolMate",
    page_icon="🤝",
    layout="wide",
    initial_sidebar_state="expanded"
)

create_tables()

# --------------------------------------------------
# CUSTOM GREEN THEME
# --------------------------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #F5F8F5;
    color: #1B3025;
    font-family: 'Segoe UI', sans-serif;
}

/* Main content spacing */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #103D2B 0%, #082D20 100%);
}

[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background-color: transparent;
    border-radius: 10px;
    padding: 10px 12px;
    transition: 0.2s;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background-color: #246344;
}

/* Headings */
h1, h2, h3 {
    color: #123D2B !important;
    font-weight: 700 !important;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #103D2B, #18764B);
    padding: 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 28px;
    box-shadow: 0 8px 24px rgba(16, 61, 43, 0.13);
}

.hero h1 {
    color: white !important;
    font-size: 38px;
    margin-bottom: 8px;
}

.hero p {
    color: #D9F5E5;
    font-size: 16px;
    margin-bottom: 0;
}

/* Section cards */
div[data-testid="stForm"] {
    background: white;
    padding: 25px;
    border: 1px solid #E1EBE3;
    border-radius: 16px;
    box-shadow: 0 4px 15px rgba(20, 60, 35, 0.05);
}


/* Input fields - improved visibility */
.stTextInput input,
.stTextArea textarea,
.stDateInput input {
    background-color: #FFFFFF !important;
    color: #173D2B !important;
    border: 1px solid #B7D5C3 !important;
    border-radius: 9px !important;
    caret-color: #176B45 !important;
}

/* Placeholder text */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #718579 !important;
    opacity: 1 !important;
}

/* Select box */
.stSelectbox div[data-baseweb="select"] {
    background-color: #FFFFFF !important;
    color: #173D2B !important;
    border-radius: 9px !important;
}

/* Text inside form fields */
.stTextInput input,
.stTextArea textarea,
.stDateInput input {
    -webkit-text-fill-color: #173D2B !important;
}


/* Buttons */
.stButton button,
.stFormSubmitButton button {
    background: linear-gradient(110deg, #176B45, #23965F);
    color: white !important;
    border: none;
    border-radius: 10px;
    padding: 10px 22px;
    font-weight: 600;
    transition: 0.2s;
}

.stButton button:hover,
.stFormSubmitButton button:hover {
    background: #105537;
    color: white !important;
    border: none;
    box-shadow: 0 4px 12px rgba(23, 107, 69, 0.2);
}

/* Metric cards */
[data-testid="stMetric"] {
    background: white;
    border: 1px solid #E1EBE3;
    padding: 20px;
    border-radius: 14px;
    box-shadow: 0 4px 14px rgba(20, 60, 35, 0.04);
}

[data-testid="stMetricLabel"] {
    color: #63816D !important;
}

[data-testid="stMetricValue"] {
    color: #176B45 !important;
    font-weight: 700;
}

/* Expanders */
[data-testid="stExpander"] {
    background: white;
    border: 1px solid #DCE9DF;
    border-radius: 12px;
}

/* Alerts */
[data-testid="stAlert"] {
    border-radius: 10px;
}

/* Divider */
hr {
    border-color: #DCE9DF;
}

/* Footer */
.footer {
    text-align: center;
    color: #789080;
    padding: 25px 0 5px;
    font-size: 13px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("""
    <div style="text-align:center; padding:20px 5px 25px;">
        <div style="font-size:48px;">🤝</div>
        <h2 style="color:white !important; margin:5px 0;">
            IEEE VolMate
        </h2>
        <p style="color:#B8DCC6; font-size:13px;">
            Volunteer Matching Agent
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    st.markdown("### NAVIGATION")

    page = st.radio(
        "Go to",
        [
            "Member Registration",
            "Organizer Dashboard",
            "Registered Members"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")

    st.markdown("""
    <div style="
        background:#185239;
        padding:15px;
        border-radius:12px;
        margin-top:20px;
    ">
        <p style="color:#CDEBD8; font-size:12px; margin:0;">
            POWERED BY
        </p>
        <h4 style="color:white; margin:5px 0;">
            AI + LangGraph
        </h4>
        <p style="color:#CDEBD8; font-size:12px; margin:0;">
            Smarter volunteer connections.
        </p>
    </div>
    """, unsafe_allow_html=True)


# --------------------------------------------------
# COMMON HERO
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🤝 IEEE VolMate</h1>
    <p>
        The AI-powered Volunteer Matching Agent
        <br>
        Connecting the right IEEE members to the right opportunities.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# MEMBER REGISTRATION
# --------------------------------------------------

if page == "Member Registration":

    st.header("🙋 Join the Volunteer Community")

    st.write(
        "Create your volunteer profile and let AI discover "
        "the opportunities that match your abilities."
    )

    members = get_members()
    events = get_events()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Registered Volunteers", len(members))

    with col2:
        st.metric("Events Created", len(events))

    st.markdown("### Your Volunteer Profile")

    with st.form("member_form"):

        name = st.text_input(
            "Full Name",
            placeholder="Enter your full name"
        )

        branch = st.text_input(
            "IEEE Student Branch",
            placeholder="e.g. CUSAT"
        )

        skills = st.text_input(
            "Skills",
            placeholder="Python, Design, Communication"
        )

        interests = st.text_input(
            "Interests",
            placeholder="AI, Robotics, Event Management"
        )

        experience = st.selectbox(
            "Experience Level",
            ["Beginner", "Intermediate", "Experienced"]
        )

        availability = st.text_input(
            "Availability",
            placeholder="Morning, Afternoon, Evening"
        )

        preferred_roles = st.text_input(
            "Preferred Roles",
            placeholder="Technical, Registration, Media"
        )

        submitted = st.form_submit_button(
            "🌱 Register as Volunteer",
            use_container_width=True
        )

        if submitted:

            if name and branch and skills and availability:

                add_member(
                    name,
                    branch,
                    skills,
                    interests,
                    experience,
                    availability,
                    preferred_roles
                )

                st.success("Your volunteer registration was successful!")

            else:
                st.warning("Please fill in the required fields.")


# --------------------------------------------------
# ORGANIZER DASHBOARD
# --------------------------------------------------

elif page == "Organizer Dashboard":

    st.header("📋 Organizer Dashboard")

    st.write(
        "Create an IEEE event and let VolMate AI find "
        "suitable volunteers for the required roles."
    )

    members = get_members()
    events = get_events()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Available Volunteer Profiles", len(members))

    with col2:
        st.metric("Events Created", len(events))

    st.markdown("### Create a New IEEE Event")

    with st.form("event_form"):

        event_name = st.text_input(
            "Event Name",
            placeholder="e.g. IEEE AI Workshop"
        )

        description = st.text_area(
            "Event Description",
            placeholder="Describe the event and its objectives..."
        )

        event_date = st.date_input("Event Date")

        event_time = st.selectbox(
            "Event Time",
            ["Morning", "Afternoon", "Evening"]
        )

        required_roles = st.text_area(
            "Required Roles and Skills",
            height=150,
            placeholder=(
                "Technical: Python, AI\n"
                "Media: Photography, Design\n"
                "Registration: Communication"
            )
        )

        submitted = st.form_submit_button(
            "✨ Create Event & Find Volunteers",
            use_container_width=True
        )

        if submitted:

            if event_name and required_roles:

                add_event(
                    event_name,
                    description,
                    str(event_date),
                    event_time,
                    required_roles
                )

                st.success("Event created successfully!")

                with st.spinner(
                    "🤖 VolMate AI is analyzing requirements "
                    "and finding suitable volunteers..."
                ):

                    try:

                        result = run_volmate_agent(
                            f"""
                            Event: {event_name}
                            Description: {description}
                            Date: {event_date}
                            Time: {event_time}
                            Required Roles: {required_roles}
                            """
                        )

                        st.markdown("---")
                        st.subheader("🤖 AI Recommendations")

                        st.markdown(result)

                    except Exception as error:

                        st.error(f"Agent error: {error}")

            else:
                st.warning("Enter the event name and required roles.")


# --------------------------------------------------
# REGISTERED MEMBERS
# --------------------------------------------------

elif page == "Registered Members":

    st.header("👥 Registered IEEE Volunteers")

    st.write(
        "Explore the members who have joined the VolMate community."
    )

    members = get_members()

    st.metric("Total Registered Volunteers", len(members))

    if members:

        for member in members:

            with st.expander(f"👤 {member[1]}  |  {member[2]}"):

                col1, col2 = st.columns(2)

                with col1:
                    st.markdown("**IEEE Branch**")
                    st.write(member[2])

                    st.markdown("**Skills**")
                    st.write(member[3])

                    st.markdown("**Interests**")
                    st.write(member[4])

                with col2:
                    st.markdown("**Experience**")
                    st.write(member[5])

                    st.markdown("**Availability**")
                    st.write(member[6])

                    st.markdown("**Preferred Roles**")
                    st.write(member[7])

    else:

        st.info("No volunteers have registered yet.")


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.markdown("""
<div class="footer">
    <p>🤝 IEEE VolMate | Connecting People. Creating Opportunities.</p>
    <p>AI-powered volunteer matching for the IEEE community.</p>
</div>
""", unsafe_allow_html=True)
