def analyze_answers(answers):
    stats = {}
    score = 0

    for ans in answers:
        topic = ans["topic"]
        correct = ans["correct"]

        if topic not in stats:
            stats[topic] = {"total": 0, "wrong": 0}

        stats[topic]["total"] += 1

        if correct:
            score += 1
        else:
            stats[topic]["wrong"] += 1

    weak_topics = []
    recommendations = []

    for topic, data in stats.items():
        error_rate = data["wrong"] / data["total"]

        if error_rate >= 0.5:
            weak_topics.append(topic)
            recommendations.append(
                f"You should revise {topic} with more practice exercises."
            )
        elif error_rate > 0:
            recommendations.append(
                f"Good progress in {topic}, but keep practicing."
            )

    return {
        "score": score,
        "weak_topics": weak_topics,
        "recommendations": recommendations
    }