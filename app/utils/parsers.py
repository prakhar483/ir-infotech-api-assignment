def parse_email_response(text: str) -> dict:
    """
    Expected model output format:

    SUBJECT: ...
    BODY:
    ...
    """
    subject = ""
    body_lines = []
    body_started = False

    for line in text.strip().splitlines():
        stripped = line.strip()

        if stripped.upper().startswith("SUBJECT:"):
            subject = stripped.split(":", 1)[1].strip()

        elif stripped.upper().startswith("BODY:"):
            body_started = True
            first_body_line = stripped.split(":", 1)[1].strip()
            if first_body_line:
                body_lines.append(first_body_line)

        elif body_started:
            body_lines.append(line)

    email_body = "\n".join(body_lines).strip()

    if not subject or not email_body:
        raise ValueError("Unable to parse subject/body from Gemini response.")

    return {
        "subject": subject,
        "email_body": email_body
    }