"""Document checklists for common Indian digital services.

The checklists are a starting point for counter work. Rules change, so the
operator must always confirm the current requirement on the official portal
before accepting an application.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Service:
    key: str
    name_en: str
    name_hi: str
    documents: tuple[str, ...]
    notes: tuple[str, ...]
    official_portal: str


SERVICES: dict[str, Service] = {
    "pan_new": Service(
        key="pan_new",
        name_en="New PAN card",
        name_hi="नया PAN कार्ड",
        documents=(
            "Proof of identity",
            "Proof of address",
            "Proof of date of birth",
            "Recent passport size photograph",
            "Signature on white paper",
        ),
        notes=(
            "Name and date of birth must match across documents.",
            "Check photo and signature size limits before uploading.",
        ),
        official_portal="https://www.incometax.gov.in",
    ),
    "aadhaar_update": Service(
        key="aadhaar_update",
        name_en="Aadhaar update",
        name_hi="आधार अपडेट",
        documents=(
            "Existing Aadhaar card or enrolment slip",
            "Supporting document for the field being updated",
            "Registered mobile number for OTP, where applicable",
        ),
        notes=(
            "Only update a field with a valid supporting document.",
            "Never share an OTP with anyone other than the resident.",
        ),
        official_portal="https://uidai.gov.in",
    ),
    "passport": Service(
        key="passport",
        name_en="Passport application",
        name_hi="पासपोर्ट आवेदन",
        documents=(
            "Proof of date of birth",
            "Proof of present address",
            "Identity proof with photograph",
            "Old passport, for reissue cases",
        ),
        notes=(
            "Address proof must show the current residential address.",
            "Book the appointment only after checking document names.",
        ),
        official_portal="https://www.passportindia.gov.in",
    ),
    "voter_id": Service(
        key="voter_id",
        name_en="Voter ID registration",
        name_hi="वोटर ID पंजीकरण",
        documents=(
            "Proof of age",
            "Proof of ordinary residence",
            "Recent passport size photograph",
        ),
        notes=(
            "Applicant must be 18 or above on the qualifying date.",
            "Check the assembly constituency before submitting.",
        ),
        official_portal="https://voters.eci.gov.in",
    ),
    "epfo_claim": Service(
        key="epfo_claim",
        name_en="EPFO claim",
        name_hi="EPFO दावा",
        documents=(
            "UAN and registered mobile number",
            "Aadhaar linked with UAN",
            "Bank account details with IFSC",
            "PAN, where applicable",
        ),
        notes=(
            "Name, date of birth and bank details must match EPFO records.",
            "Complete KYC before filing the claim.",
        ),
        official_portal="https://www.epfindia.gov.in",
    ),
    "driving_licence": Service(
        key="driving_licence",
        name_en="Driving licence",
        name_hi="ड्राइविंग लाइसेंस",
        documents=(
            "Proof of age",
            "Proof of address",
            "Learner licence, for permanent licence",
            "Medical certificate, where applicable",
        ),
        notes=(
            "Select the correct RTO before proceeding.",
            "Check the vehicle class carefully.",
        ),
        official_portal="https://parivahan.gov.in",
    ),
    "income_certificate": Service(
        key="income_certificate",
        name_en="Income certificate",
        name_hi="आय प्रमाण पत्र",
        documents=(
            "Identity proof",
            "Address proof",
            "Income proof or self declaration, as required by the state",
            "Recent photograph",
        ),
        notes=(
            "Requirements differ by state, confirm on the state portal.",
        ),
        official_portal="State e-district portal of the applicant",
    ),
    "ration_card": Service(
        key="ration_card",
        name_en="Ration card",
        name_hi="राशन कार्ड",
        documents=(
            "Identity proof of head of family",
            "Address proof",
            "Aadhaar of family members, where required",
            "Family photograph, where required",
        ),
        notes=(
            "Requirements differ by state, confirm on the state portal.",
            "Check that no member is already listed on another card.",
        ),
        official_portal="State food and civil supplies portal",
    ),
}


def list_services() -> list[Service]:
    return sorted(SERVICES.values(), key=lambda service: service.key)


def get_service(key: str) -> Service:
    normalized = key.strip().lower().replace("-", "_").replace(" ", "_")
    if normalized not in SERVICES:
        known = ", ".join(sorted(SERVICES))
        raise KeyError(f"Unknown service {key!r}. Known services: {known}")
    return SERVICES[normalized]


def checklist_text(key: str, language: str = "en") -> str:
    service = get_service(key)
    title = service.name_hi if language == "hi" else service.name_en
    lines = [title, ""]
    lines.append("Documents to bring:" if language != "hi" else "साथ लाने वाले दस्तावेज़:")
    lines.extend(f"- {document}" for document in service.documents)
    lines.append("")
    lines.append("Check before submitting:" if language != "hi" else "जमा करने से पहले जाँचें:")
    lines.extend(f"- {note}" for note in service.notes)
    lines.append("")
    lines.append(f"Official portal: {service.official_portal}")
    lines.append("Confirm the current requirement on the official portal before applying.")
    return "\n".join(lines)
