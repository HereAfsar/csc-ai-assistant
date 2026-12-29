"""Plain, human sounding draft generators for RTI and grievance letters.

These produce drafts only. The applicant must read, correct and sign the
final letter before submitting it anywhere.
"""

from __future__ import annotations


def _clean(value: str, field: str) -> str:
    text = " ".join(value.split())
    if not text:
        raise ValueError(f"{field} must not be empty.")
    return text


def rti_draft(
    applicant_name: str,
    applicant_address: str,
    public_authority: str,
    subject: str,
    questions: list[str],
) -> str:
    name = _clean(applicant_name, "applicant_name")
    address = _clean(applicant_address, "applicant_address")
    authority = _clean(public_authority, "public_authority")
    subject_text = _clean(subject, "subject")
    cleaned_questions = [_clean(question, "question") for question in questions]
    if not cleaned_questions:
        raise ValueError("At least one question is required.")

    lines = [
        "To,",
        "The Public Information Officer,",
        authority,
        "",
        f"Subject: Request for information regarding {subject_text}",
        "",
        "Sir/Madam,",
        "",
        "Under the Right to Information Act, 2005, I request the following information:",
        "",
    ]
    lines.extend(f"{index}. {question}" for index, question in enumerate(cleaned_questions, 1))
    lines.extend(
        [
            "",
            "Please provide the information within the time limit given in the Act.",
            "If any part of this request belongs to another public authority, please",
            "transfer that part under Section 6(3) and inform me.",
            "",
            "Yours faithfully,",
            name,
            address,
        ]
    )
    return "\n".join(lines)


def grievance_draft(
    applicant_name: str,
    applicant_address: str,
    department: str,
    subject: str,
    problem: str,
    requested_action: str,
    reference: str = "",
) -> str:
    name = _clean(applicant_name, "applicant_name")
    address = _clean(applicant_address, "applicant_address")
    department_text = _clean(department, "department")
    subject_text = _clean(subject, "subject")
    problem_text = _clean(problem, "problem")
    action_text = _clean(requested_action, "requested_action")

    lines = [
        "To,",
        department_text,
        "",
        f"Subject: {subject_text}",
        "",
    ]
    if reference.strip():
        lines.extend([f"Reference: {_clean(reference, 'reference')}", ""])
    lines.extend(
        [
            "Sir/Madam,",
            "",
            problem_text,
            "",
            f"I request you to {action_text}.",
            "",
            "All supporting documents are attached with this letter. Please decide",
            "the matter on the documents and evidence provided.",
            "",
            "Yours faithfully,",
            name,
            address,
        ]
    )
    return "\n".join(lines)
