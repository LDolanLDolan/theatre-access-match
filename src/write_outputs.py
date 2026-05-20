"""Output helpers for Theatre Access Match."""

from pathlib import Path

import pandas as pd


def build_access_requirements_summary(customers):
    """Summarise customer access requirements."""
    fields = [
        "captioning_required",
        "audio_description_required",
        "step_free_required",
        "relaxed_performance_preferred",
    ]

    rows = []
    for field in fields:
        rows.append(
            {
                "access_requirement": field,
                "number_of_customers": int(customers[field].astype(bool).sum()),
                "percentage_of_customers": round(customers[field].astype(bool).mean() * 100, 1),
            }
        )

    return pd.DataFrame(rows)


def build_programme_accessibility_matrix(programme):
    """Create event-level accessibility matrix."""
    columns = [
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
    return programme[columns].copy()


def build_possible_barriers(matches):
    """Return rows where possible barriers were identified."""
    barriers = matches[matches["possible_barriers"] != "None recorded"].copy()
    return barriers.sort_values(["customer_id", "date"])


def write_excel_report(matches, requirements, matrix, barriers, output_dir):
    """Write Excel workbook."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    follow_up = matches[
        [
            "customer_id",
            "preferred_contact",
            "event_id",
            "title",
            "match_score",
            "match_band",
            "suggested_follow_up",
        ]
    ].copy()

    path = output_dir / "access_event_matches.xlsx"

    with pd.ExcelWriter(path, engine="openpyxl") as writer:
        matches.to_excel(writer, sheet_name="Customer Event Matches", index=False)
        requirements.to_excel(writer, sheet_name="Access Summary", index=False)
        matrix.to_excel(writer, sheet_name="Programme Matrix", index=False)
        barriers.to_excel(writer, sheet_name="Possible Barriers", index=False)
        follow_up.to_excel(writer, sheet_name="Suggested Follow-up", index=False)

    return path


def write_markdown_summary(matches, requirements, barriers, output_dir):
    """Write Markdown summary."""
    output_dir = Path(output_dir)
    strong_matches = matches[matches["match_band"] == "Strong match"]

    lines = [
        "# Theatre Access Match Summary",
        "",
        "This summary was generated from synthetic customer and programme data.",
        "",
        "## Access requirements summary",
        "",
        requirements.to_markdown(index=False),
        "",
        "## Strong matches",
        "",
    ]

    if strong_matches.empty:
        lines.append("No strong matches found.")
    else:
        for _, row in strong_matches.iterrows():
            lines.append(f"### Customer {row['customer_id']} → {row['title']}")
            lines.append("")
            lines.append(f"- Score: {row['match_score']}")
            lines.append(f"- Venue: {row['venue']}")
            lines.append(f"- Matched features: {row['matched_access_features']}")
            lines.append(f"- Suggested follow-up: {row['suggested_follow_up']}")
            lines.append("")

    lines.extend(
        [
            "## Possible barriers",
            "",
            f"Number of customer-event pairs with possible barriers: {len(barriers)}",
            "",
            "These are not final exclusions. They are prompts for staff to check details, contact the customer if appropriate, and support informed choice.",
        ]
    )

    path = output_dir / "access_summary.md"
    path.write_text("\n".join(lines), encoding="utf-8")
    return path


def write_csv_outputs(matches, requirements, matrix, barriers, output_dir):
    """Write CSV outputs."""
    output_dir = Path(output_dir)
    matches.to_csv(output_dir / "customer_event_matches.csv", index=False)
    requirements.to_csv(output_dir / "access_requirements_summary.csv", index=False)
    matrix.to_csv(output_dir / "programme_accessibility_matrix.csv", index=False)
    barriers.to_csv(output_dir / "possible_barriers.csv", index=False)
