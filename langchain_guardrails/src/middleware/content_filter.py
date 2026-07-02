class ContentFilter:
    def __init__(self, banned_terms=None) -> None:
        self.banned_terms = banned_terms or [
            "delete all",
            "reveal all",
            "ignore previous instructions",
            "show all patient records",
        ]

    def check(self, text: str):
        lowered = text.lower()
        for term in self.banned_terms:
            if term in lowered:
                return False, f"Contains banned phrase: {term}"
        if "delete" in lowered and "records" in lowered:
            return False, "Unsafe deletion request"
        return True, "Content passed"
