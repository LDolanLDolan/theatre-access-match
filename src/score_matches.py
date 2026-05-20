"""Access matching and scoring logic."""


def as_bool(value):
    """Convert likely boolean values to bool."""
    if isinstance(value, bool):
        return value
    if isinstance(value, str):
        return value.strip().lower() in ["true", "yes", "1", "y"]
    return bool(value)


def score_customer_event(customer, event):
    """Score one customer-event match out of 100."""
    score = 100
    matched_features = []
    possible_barriers = []

    checks = [
        (
            "captioning",
            as_bool(customer["captioning_required"]),
            as_bool(event["captioned"]),
            "Captioning required but event is not listed as captioned.",
        ),
        (
            "audio description",
            as_bool(customer["audio_description_required"]),
            as_bool(event["audio_described"]),
            "Audio description required but event is not listed as audio-described.",
        ),
        (
            "step-free access",
            as_bool(customer["step_free_required"]),
            as_bool(event["step_free"]),
            "Step-free access required but venue/event is not listed as step-free.",
        ),
        (
            "relaxed performance",
            as_bool(customer["relaxed_performance_preferred"]),
            as_bool(event["relaxed"]),
            "Relaxed performance preferred but event is not listed as relaxed.",
        ),
    ]

    for label, required, available, barrier_text in checks:
        if required and available:
            matched_features.append(label)
        elif required and not available:
            score -= 25
            possible_barriers.append(barrier_text)

    seat_preference = str(customer["seat_preference"]).lower()
    seating_notes = str(event["seating_notes"]).lower()

    if seat_preference and seat_preference != "nan":
        if seat_preference in seating_notes or seat_preference == "flexible":
            matched_features.append(f"seat preference: {seat_preference}")
        else:
            score -= 10
            possible_barriers.append(f"Seat preference may need checking: {seat_preference}.")

    sensory_preference = str(customer["sensory_preference"]).lower()
    content_notes = str(event["content_notes"]).lower()

    if sensory_preference == "low-noise":
        if any(term in content_notes for term in ["loud", "amplified", "sound effects"]):
            score -= 15
            possible_barriers.append("Customer prefers low-noise; event notes mention louder sound elements.")
        else:
            matched_features.append("sensory preference: low-noise")

    score = max(score, 0)

    return score, matched_features, possible_barriers


def match_band(score):
    """Convert numeric score into a match band."""
    if score >= 85:
        return "Strong match"
    if score >= 65:
        return "Possible match - check details"
    if score >= 40:
        return "Limited match - contact before booking"
    return "Poor match"
