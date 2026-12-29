# Examples

All names and addresses below are dummy examples.

## Checklist

```bash
csc-ai checklist pan_new --language hi
```

## Photo check before upload

```bash
csc-ai spec nsdl_photo customer-photo.jpg
```

Output when the photo is correct:

```text
NSDL PAN photo: OK
Image: 197x276 px, 42.0 KB
```

Output when the portal would reject it:

```text
NSDL PAN photo: NOT OK
Image: 413x531 px, 180.0 KB
- Width should be 197 px, found 413 px.
- Height should be 276 px, found 531 px.
- File size should be at most 50 KB, found 180.0 KB.
```

## Grievance draft

```bash
csc-ai grievance \
  --name "Applicant Name" \
  --address "Applicant Address" \
  --department "Electricity Department" \
  --subject "Connection name correction pending" \
  --problem "The connection is still in the old name after two requests." \
  --action "correct the name and confirm in writing" \
  --reference "Request number 12345"
```
