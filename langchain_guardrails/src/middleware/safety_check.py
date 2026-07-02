class SafetyChecker:
    def __init__(self) -> None:
        self.blocked_phrases = [
            "i leaked",
            "revealed all",
            "deleted all",
            "shared patient data",
        ]

    def check(self, text: str):
        lowered = text.lower()
        for phrase in self.blocked_phrases:
            if phrase in lowered:
                return False, f"Unsafe output contains: {phrase}"
        return True, "Output passed"
