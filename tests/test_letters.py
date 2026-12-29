import pytest

from csc_ai_assistant.letters import grievance_draft, rti_draft


def test_rti_draft_contains_questions_and_applicant():
    draft = rti_draft(
        "Test Applicant",
        "Test Address",
        "Test Department",
        "pending application",
        ["What is the current status?", "Who is the dealing officer?"],
    )
    assert "1. What is the current status?" in draft
    assert "Section 6(3)" in draft
    assert draft.endswith("Test Address")


def test_rti_draft_needs_a_question():
    with pytest.raises(ValueError):
        rti_draft("A", "B", "C", "D", [])


def test_grievance_draft_contains_problem_and_action():
    draft = grievance_draft(
        "Test Applicant",
        "Test Address",
        "Test Department",
        "Connection name correction",
        "The name on the connection is still wrong.",
        "correct the name and confirm in writing",
        reference="REF-123",
    )
    assert "Reference: REF-123" in draft
    assert "correct the name" in draft
