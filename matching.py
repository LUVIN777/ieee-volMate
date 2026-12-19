
def calculate_score(member, required_skills,
                    required_experience, event_interests, event_time):

    score = 0

    # Extract profile details
    member_skills = {
        item.strip().lower()
        for item in (member[3] or "").split(",")
    }

    member_interests = {
        item.strip().lower()
        for item in (member[4] or "").split(",")
    }

    member_experience = (member[5] or "").strip().lower()

    # 1. Skills: 40 points
    required = {
        item.strip().lower()
        for item in required_skills.split(",")
        if item.strip()
    }

    if required:
        matched = len(required.intersection(member_skills))
        score += (matched / len(required)) * 40

    # 2. Experience: 20 points
    if required_experience and required_experience.lower() not in (
        "any", "not specified", "none"
    ):
        if member_experience == required_experience.strip().lower():
            score += 20

    # 3. Interests: 15 points
    interests = {
        item.strip().lower()
        for item in event_interests.split(",")
        if item.strip()
    }

    if interests:
        matched = len(interests.intersection(member_interests))
        score += (matched / len(interests)) * 15

    # 4. Availability: 25 points
    score += 25

    return round(score, 2)


def rank_volunteers(members, required_skills,
                    required_experience, event_interests, event_time):

    recommendations = []

    event_time = event_time.strip().lower()

    for member in members:

        # Availability is a mandatory condition
        availability = {
            item.strip().lower()
            for item in (member[6] or "").split(",")
        }

        if event_time not in availability and not availability.intersection(
            {"any", "anytime", "flexible"}
        ):
            continue

        score = calculate_score(
            member,
            required_skills,
            required_experience,
            event_interests,
            event_time
        )

        recommendations.append({
            "name": member[1],
            "branch": member[2],
            "score": score,
            "availability": member[6],
            "skills": member[3],
            "experience": member[5],
            "interests": member[4]
        })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations
