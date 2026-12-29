# CSC AI Assistant

[![CI](https://github.com/HereAfsar/csc-ai-assistant/actions/workflows/ci.yml/badge.svg)](https://github.com/HereAfsar/csc-ai-assistant/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](pyproject.toml)

An offline-first AI toolkit for CSC centres, cyber cafes and digital service
counters in India.

Live demo: https://hereafsar.github.io/csc-ai-assistant/

Every day, counter operators answer the same questions. Which documents for a
new PAN card. Why did the portal reject this photo. How do I write this RTI so
it sounds like a person wrote it. CSC AI Assistant turns that repeated work
into fast, checkable tools that run on the counter computer, with optional AI
drafting help when the operator chooses to enable it.

## Why this exists

- Customers should not make two trips because one document was missing.
- Photo and signature uploads should pass the first time, not the fifth.
- Letters should state the real problem, date and reference, in plain words.
- Customer documents are private. The core tools work offline and send
  nothing anywhere.

## Features

- Document checklists in English and Hindi for PAN, Aadhaar update, passport,
  voter ID, EPFO claim, driving licence, income certificate and ration card.
- Photo and signature specification checker with CSC presets, including
  NSDL PAN photo 197x276 px and signature 354x157 px.
- RTI application draft generator with numbered questions.
- Grievance letter draft generator for departments and portals.
- Optional AI drafting through the operator own OpenAI API key. Off by
  default. No key is stored in this repository.
- Static web demo in `index.html` that can be hosted on GitHub Pages.
- Zero runtime dependencies. Python standard library only.

## Quick start

```bash
git clone https://github.com/HereAfsar/csc-ai-assistant.git
cd csc-ai-assistant
python -m pip install -e .
```

List services and print a checklist:

```bash
csc-ai services
csc-ai checklist pan_new
csc-ai checklist aadhaar_update --language hi
```

Check a photo before uploading it to a portal:

```bash
csc-ai presets
csc-ai spec nsdl_photo customer-photo.jpg
csc-ai spec nsdl_signature --width 354 --height 157 --size-kb 38
```

Draft an RTI application:

```bash
csc-ai rti \
  --name "Applicant Name" \
  --address "Applicant Address" \
  --authority "Department Name" \
  --subject "pending application status" \
  --question "What is the current status of my application?" \
  --question "Which officer is dealing with it?"
```

Draft a grievance letter:

```bash
csc-ai grievance \
  --name "Applicant Name" \
  --address "Applicant Address" \
  --department "Department Name" \
  --subject "Name correction pending" \
  --problem "The name is still wrong after two visits." \
  --action "correct the name and confirm in writing"
```

## Optional AI drafting

AI help is disabled unless the operator sets both variables:

```bash
export OPENAI_API_KEY="your own key"
export OPENAI_MODEL="your chosen model"
csc-ai ai-check
csc-ai improve "sir my name is wrong in connection please correct it"
```

The AI prompt instructs the model to keep every fact from the original draft
and never invent names, dates, amounts, rules or reference numbers. The final
draft must still be read and approved by a person before it is sent.

Never paste a customer Aadhaar number, PAN, bank detail, OTP or password into
any AI tool, including this one.

## Web demo

Open `index.html` in a browser, or publish the repository with GitHub Pages.
The demo generates checklists in the browser. It makes no network calls.

## Project structure

```text
src/csc_ai_assistant/
  services.py   document checklists
  specs.py      photo and signature specification checks
  letters.py    RTI and grievance draft generators
  ai.py         optional AI drafting, off by default
  cli.py        command line interface
tests/          pytest test suite
docs/           roadmap and design notes
examples/       sample commands and output
index.html      static web demo
```

## Development

```bash
python -m pip install -e ".[dev]"
python -m pytest
```

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) first.
Good first contributions are new service checklists with an official portal
link, state-specific document lists, and Hindi translations.

## Roadmap

See [docs/ROADMAP.md](docs/ROADMAP.md). Planned work includes more state
services, a photo resize helper, printable customer slips and a Gujarati
checklist translation.

## Disclaimer

Checklists and size presets are a starting point for counter work. Government
rules, fees and portal limits change. Always confirm the current requirement
on the official portal before accepting or submitting an application. This
project is not affiliated with CSC e-Governance Services India Limited, UIDAI,
the Income Tax Department or any government body.

## License

MIT. See [LICENSE](LICENSE).
