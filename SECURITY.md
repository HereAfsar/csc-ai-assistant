# Security Policy

## Customer data

This toolkit is designed for counters that handle sensitive documents.

- Core tools run offline and store nothing.
- Optional AI drafting sends only the text the operator passes to the
  improve command, to the API provider the operator configured.
- Never pass Aadhaar numbers, PAN, bank details, OTPs or passwords to the
  AI drafting command.
- API keys belong in environment variables, never in code or commits.

## Reporting a vulnerability

Open a GitHub issue with the label security, without including any real
customer data or secret. Describe the problem and the steps to reproduce it
with dummy data only.
