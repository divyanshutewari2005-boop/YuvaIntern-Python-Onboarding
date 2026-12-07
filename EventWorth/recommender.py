
def calculate_match(user, event):

    score = 0

    # Profession matching
    professions = [
        p.strip().lower()
        for p in event["professions"].split(",")
    ]

    if user["profession"].lower() in professions:
        score += 30

    # Interest matching
    event_interests = {
        item.strip().lower()
        for item in event["interests"].split(",")
    }

    user_interests = {
        item.strip().lower()
        for item in user["interests"].split(",")
    }

    if user_interests:
        matched = event_interests.intersection(user_interests)
        score += 25 * len(matched) / len(user_interests)

    # Skill matching
    event_skills = {
        item.strip().lower()
        for item in event["skills"].split(",")
    }

    user_skills = {
        item.strip().lower()
        for item in user["skills"].split(",")
    }

    if user_skills:
        matched = event_skills.intersection(user_skills)
        score += 20 * len(matched) / len(user_skills)

    # Experience level matching
    levels = ["beginner", "intermediate", "advanced"]

    user_level = user["experience"].lower()
    event_level = event["experience_level"].lower()

    if user_level == event_level:
        score += 15
    elif user_level in levels and event_level in levels:
        difference = abs(
            levels.index(user_level) -
            levels.index(event_level)
        )
        score += max(0, 15 - (difference * 7.5))

    # Budget matching
    if float(event["cost"]) <= float(user["budget"]):
        score += 5

    # Mode matching
    if user["mode"] == "Both" or user["mode"] == event["mode"]:
        score += 5

    return round(score, 2)


def recommend_events(user, events):

    recommendations = []

    for event in events:
        match_score = calculate_match(user, event)

        recommendations.append({
            "event": event,
            "score": match_score
        })

    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations
