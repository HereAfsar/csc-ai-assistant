import pytest

from csc_ai_assistant.services import checklist_text, get_service, list_services


def test_services_are_listed():
    keys = [service.key for service in list_services()]
    assert "pan_new" in keys
    assert "aadhaar_update" in keys
    assert len(keys) >= 8


def test_checklist_english_and_hindi():
    english = checklist_text("pan_new", "en")
    hindi = checklist_text("pan_new", "hi")
    assert "New PAN card" in english
    assert "नया PAN कार्ड" in hindi
    assert "official portal" in english.lower()


def test_unknown_service_is_rejected():
    with pytest.raises(KeyError):
        get_service("not_a_service")
