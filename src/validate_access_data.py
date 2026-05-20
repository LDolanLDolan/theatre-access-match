"""Validation helpers for Theatre Access Match."""

CUSTOMER_REQUIRED_COLUMNS = [
    "customer_id",
    "preferred_contact",
    "seat_preference",
    "sensory_preference",
    "captioning_required",
    "audio_description_required",
    "step_free_required",
    "relaxed_performance_preferred",
]

PROGRAMME_REQUIRED_COLUMNS = [
    "event_id",
    "title",
    "date",
    "venue",
    "captioned",
    "audio_described",
    "relaxed",
    "step_free",
    "seating_notes",
    "content_notes",
]


def validate_columns(df, required_columns, dataset_name):
    """Validate required columns are present."""
    missing = [col for col in required_columns if col not in df.columns]
    if missing:
        raise ValueError(f"{dataset_name} is missing columns: {missing}")
    return True


def validate_inputs(customers, programme):
    """Validate both input datasets."""
    validate_columns(customers, CUSTOMER_REQUIRED_COLUMNS, "Customer dataset")
    validate_columns(programme, PROGRAMME_REQUIRED_COLUMNS, "Programme dataset")
    return True
