# Theatre Access Match

**A small CRM-style tool for matching audience access preferences with theatre programme accessibility.**

Author:

## Overview

Theatre Access Match is a lightweight data project that helps theatres, festivals, and arts organisations connect audience access preferences with suitable events in a programme.

The project is designed around a simple idea:

> Access information should not sit passively in a database. It should help venues welcome people more thoughtfully.

The tool compares two datasets:

1. audience/customer access preferences
2. theatre programme accessibility features

It then creates:

- customer-to-event match scores
- matched access features
- possible barriers
- suggested follow-up notes
- Excel reports
- a Markdown summary

## Use cases

The project can support:

- small theatres
- fringe festivals
- touring companies
- community arts organisations
- venue access teams
- CRM/data portfolio demonstrations

## Input files

Example input files are included in:

```text
data/customers_example.csv
data/programme_example.csv
```

### Customer access preferences

Required fields:

```text
customer_id
preferred_contact
seat_preference
sensory_preference
captioning_required
audio_description_required
step_free_required
relaxed_performance_preferred
```

Optional fields:

```text
access_notes
```

### Programme events

Required fields:

```text
event_id
title
date
venue
captioned
audio_described
relaxed
step_free
seating_notes
content_notes
```

## Outputs

The tool writes:

```text
outputs/
├── access_event_matches.xlsx
├── access_summary.md
├── customer_event_matches.csv
├── access_requirements_summary.csv
├── programme_accessibility_matrix.csv
└── possible_barriers.csv
```

The Excel workbook contains sheets for:

- Customer Event Matches
- Access Requirements Summary
- Programme Accessibility Matrix
- Possible Barriers
- Suggested Follow-up

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/build_matches.py
```

## Scoring logic

Each customer-event pair receives a score out of 100.

The score rewards:

- captioning match
- audio description match
- step-free access match
- relaxed performance match
- seating preference match
- sensory preference match

The score is not a final judgement. It is a support tool to help staff identify good options and possible barriers.

## Ethical note

This project handles access preferences. In a real organisation, this data should be treated as sensitive, consent-based, and need-to-know.

Do not expose personal access notes publicly. The example data in this repository is synthetic.

## Suggested future enhancements

- Streamlit dashboard
- CRM import/export
- email template generation
- anonymised reporting
- venue-level access matrix
- customer consent tracking
- content warning matching
- wheelchair space inventory
- companion ticket support
- British Sign Language interpreted event matching

## Disclaimer

This is a demonstration and operations-support project. It is not a replacement for direct access consultation, individual choice, or venue responsibility.
