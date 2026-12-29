# Contributing

Thank you for helping CSC and digital service operators work faster.

## Ground rules

- Accuracy first. Every new checklist or size preset needs an official
  portal link in the pull request description.
- No customer data. Never commit a real name, Aadhaar number, PAN, phone
  number, bank detail, OTP, password or document image.
- Offline first. Core features must work without network access and without
  an API key.
- Plain language. Write checklists a first-time customer can understand.
- Tests required. New behaviour needs a pytest test.

## Development setup

```bash
git clone https://github.com/HereAfsar/csc-ai-assistant.git
cd csc-ai-assistant
python -m pip install -e ".[dev]"
python -m pytest
```

## Good first contributions

- A state-specific checklist, for example a Gujarat income certificate list.
- Hindi or Gujarati translations of existing checklists.
- A new photo or signature preset with the portal limit as proof.
- Documentation fixes and clearer examples.

## Pull requests

Keep each pull request to one change. Describe what changed, why it is
correct, and how you tested it. Screenshots are welcome for the web demo.
