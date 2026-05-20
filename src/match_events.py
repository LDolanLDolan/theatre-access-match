"""Build customer-event access matches."""

import pandas as pd

from score_matches import score_customer_event, match_band


def build_customer_event_matches(customers, programme):
    """Create scored match table for every customer-event pair."""
    rows = []

    for _, customer in customers.iterrows():
        for _, event in programme.iterrows():
            score, matched_features, possible_barriers = score_customer_event(customer, event)

            rows.append(
                {
                    "customer_id": customer["customer_id"],
                    "preferred_contact": customer["preferred_contact"],
                    "event_id": event["event_id"],
                    "title": event["title"],
                    "date": event["date"],
                    "venue": event["venue"],
                    "match_score": score,
                    "match_band": match_band(score),
                    "matched_access_features": "; ".join(matched_features) if matched_features else "None recorded",
                    "possible_barriers": "; ".join(possible_barriers) if possible_barriers else "None recorded",
                    "suggested_follow_up": create_follow_up_note(customer, event, score, possible_barriers),
                }
            )

    return pd.DataFrame(rows).sort_values(
        ["customer_id", "match_score", "date"],
        ascending=[True, False, True],
    )


def create_follow_up_note(customer, event, score, possible_barriers):
    """Create a plain-language follow-up note."""
    contact = customer["preferred_contact"]

    if score >= 85:
        return f"Good candidate for {contact} recommendation. Mention matched access features and confirm booking preferences."

    if possible_barriers:
        return f"Contact by {contact} before recommending. Check: " + " ".join(possible_barriers)

    return f"Possible recommendation by {contact}, but confirm access preferences before booking."
