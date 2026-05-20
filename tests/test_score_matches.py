import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
sys.path.append(str(SRC))

from score_matches import score_customer_event, match_band


def test_strong_match():
    customer = {
        "captioning_required": True,
        "audio_description_required": False,
        "step_free_required": True,
        "relaxed_performance_preferred": False,
        "seat_preference": "aisle",
        "sensory_preference": "standard",
    }

    event = {
        "captioned": True,
        "audio_described": False,
        "step_free": True,
        "relaxed": False,
        "seating_notes": "Aisle seats available",
        "content_notes": "Standard performance",
    }

    score, matched, barriers = score_customer_event(customer, event)

    assert score >= 85
    assert match_band(score) == "Strong match"
    assert not barriers


def test_barrier_match():
    customer = {
        "captioning_required": True,
        "audio_description_required": True,
        "step_free_required": True,
        "relaxed_performance_preferred": True,
        "seat_preference": "front",
        "sensory_preference": "low-noise",
    }

    event = {
        "captioned": False,
        "audio_described": False,
        "step_free": False,
        "relaxed": False,
        "seating_notes": "Balcony seating",
        "content_notes": "Loud amplified sound",
    }

    score, matched, barriers = score_customer_event(customer, event)

    assert score < 50
    assert barriers
