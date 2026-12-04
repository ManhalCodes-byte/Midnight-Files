
# ==================================================
# NOVA INTELLIGENCE ENGINE
# Midnight Files
# ==================================================

ANALYSIS_REQUIREMENTS = {
    "fingerprint": "Fingerprint Analysis",
    "access_log": "Access Log Analysis",
    "cctv": "CCTV Analysis"
}


# ==================================================
# NORMALIZE PLAYER PROGRESS
# ==================================================

def normalize_text(value):
    return value.lower().replace("-", " ").replace("_", " ")


def get_completed_analyses(analyses):

    completed = []

    for analysis in analyses:
        normalized = normalize_text(analysis)

        if "fingerprint" in normalized:
            completed.append("fingerprint")

        elif "access" in normalized or "log" in normalized:
            completed.append("access_log")

        elif "cctv" in normalized or "camera" in normalized:
            completed.append("cctv")

    return set(completed)


# ==================================================
# INVESTIGATION STATUS
# ==================================================

def get_investigation_status(evidence, analyses):

    completed = get_completed_analyses(analyses)

    pending = [
        name
        for key, name in ANALYSIS_REQUIREMENTS.items()
        if key not in completed
    ]

    return {
        "evidence_count": len(evidence),
        "completed_analyses": len(completed),
        "pending_analyses": pending,
        "investigation_ready": len(pending) == 0
    }


# ==================================================
# CONTEXTUAL HINT GENERATOR
# ==================================================

def generate_contextual_hint(evidence, analyses):

    status = get_investigation_status(evidence, analyses)

    if status["evidence_count"] == 0:
        return (
            "Detective, we have no evidence yet. "
            "Explore the investigation locations and collect "
            "the available clues first."
        )

    if status["completed_analyses"] == 0:
        return (
            "Good start. You have collected evidence, but "
            "we have not analyzed it yet. Begin with the "
            "fingerprint, access-log and CCTV reports."
        )

    if status["pending_analyses"]:

        pending_text = ", ".join(status["pending_analyses"])

        return (
            f"We have completed {status['completed_analyses']} "
            f"analysis task(s). The remaining analyses are: "
            f"{pending_text}. Complete them before drawing "
            "a conclusion."
        )

    return (
        "All three evidence analyses are complete. "
        "Now compare the findings through evidence correlation. "
        "Look for facts that independently support the same suspect."
    )


# ==================================================
# QUESTION UNDERSTANDING
# ==================================================

def generate_nova_response(
    player_message,
    case_id,
    evidence_collected,
    analysis_completed
):

    message = normalize_text(player_message)

    evidence = evidence_collected
    analyses = analysis_completed

    status = get_investigation_status(evidence, analyses)

    # ----------------------------------------------
    # INVESTIGATION PROGRESS
    # ----------------------------------------------

    if any(word in message for word in [
        "progress", "status", "where am i", "how far"
    ]):

        pending = status["pending_analyses"]

        if pending:
            next_step = ", ".join(pending)
        else:
            next_step = "Evidence correlation"

        return (
            f"Investigation report for {case_id}: "
            f"{status['evidence_count']} evidence item(s) collected. "
            f"{status['completed_analyses']} of 3 analyses completed. "
            f"Your next step is {next_step}."
        )

    # ----------------------------------------------
    # HINTS
    # ----------------------------------------------

    if any(word in message for word in [
        "hint", "help", "stuck", "what should i do", "next step"
    ]):

        return generate_contextual_hint(evidence, analyses)

    # ----------------------------------------------
    # EVIDENCE
    # ----------------------------------------------

    if any(word in message for word in [
        "evidence", "clue", "collected"
    ]):

        if not evidence:
            return (
                "No evidence has been recorded yet. "
                "Explore the investigation locations first."
            )

        evidence_list = ", ".join(evidence)

        return (
            f"You currently have {len(evidence)} evidence item(s): "
            f"{evidence_list}. "
            f"{generate_contextual_hint(evidence, analyses)}"
        )

    # ----------------------------------------------
    # SUSPECTS AND CULPRIT
    # ----------------------------------------------

    if any(word in message for word in [
        "suspect", "culprit", "who did it", "who is guilty"
    ]):

        if not status["investigation_ready"]:
            return (
                "We should not accuse anyone based on assumptions. "
                + generate_contextual_hint(evidence, analyses)
            )

        return (
            "All three analyses are complete. Review the evidence "
            "correlation results. We must identify the suspect "
            "supported by the combined findings."
        )

    # ----------------------------------------------
    # SEARCH ALGORITHMS
    # ----------------------------------------------

    if any(word in message for word in [
        "algorithm", "astar", "a star", "bfs", "dfs", "gbfs"
    ]):

        return (
            "A* evaluates each possible route using "
            "f(n) = g(n) + h(n). "
            "g(n) is the actual cost so far, while h(n) estimates "
            "the remaining cost. With an admissible heuristic, "
            "A* can find an optimal path."
        )

    # ----------------------------------------------
    # DEFAULT RESPONSE
    # ----------------------------------------------

    return (
        f"I'm NOVA, your investigation assistant for {case_id}. "
        f"{generate_contextual_hint(evidence, analyses)} "
        "Ask me about your progress, evidence, suspects or algorithms."
    )
