import pytest

from csc_ai_assistant.ai import AIUnavailable, ai_configured, improve_draft
from csc_ai_assistant.cli import main


def test_ai_is_off_without_environment(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_MODEL", raising=False)
    assert not ai_configured()
    with pytest.raises(AIUnavailable):
        improve_draft("Please correct my name.")


def test_cli_checklist(capsys):
    assert main(["checklist", "pan_new"]) == 0
    assert "New PAN card" in capsys.readouterr().out


def test_cli_spec_failure_exit_code(capsys):
    code = main(
        ["spec", "nsdl_photo", "--width", "100", "--height", "100", "--size-kb", "90"]
    )
    assert code == 1
    assert "NOT OK" in capsys.readouterr().out
