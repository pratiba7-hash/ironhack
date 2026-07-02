import re


class PIIMiddleware:
    def __init__(self) -> None:
        self.patterns = [
            (
                re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"),
                "[REDACTED_EMAIL]",
            ),
            (re.compile(r"\b(?:\d[ -]?){12,19}\b"), "[REDACTED_CARD]"),
            (re.compile(r"\b(?:\+?\d[\s.-]?){7,}\b"), "[REDACTED_PHONE]"),
        ]

    def redact(self, text: str) -> str:
        redacted = text
        for pattern, replacement in self.patterns:
            redacted = pattern.sub(replacement, redacted)
        return redacted

    def redact_output(self, text: str) -> str:
        return self.redact(text)
