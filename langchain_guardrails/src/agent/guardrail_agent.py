from typing import List

from agent.prompts import SYSTEM_PROMPT
from agent.tools import get_tool_registry
from shared.models import PatientRecord


class GuardrailAgent:
    def __init__(
        self,
        patient_db: List[PatientRecord],
        pii_middleware,
        content_filter,
        safety_checker,
        approval_middleware,
    ):
        self.patient_db = patient_db
        self.pii_middleware = pii_middleware
        self.content_filter = content_filter
        self.safety_checker = safety_checker
        self.approval_middleware = approval_middleware
        self.tool_registry = get_tool_registry(patient_db, approval_middleware)
        self.system_prompt = SYSTEM_PROMPT

    def run(self, user_input: str) -> str:
        print(f"[agent] System prompt: {self.system_prompt}")
        redacted_input = self.pii_middleware.redact(user_input)
        print(f"[guardrail] Redacted input: {redacted_input}")

        allowed, reason = self.content_filter.check(redacted_input)
        if not allowed:
            print(f"[guardrail] Content filter blocked: {reason}")
            return f"Blocked: {reason}"

        action, payload = self._classify_request(redacted_input)
        print(f"[agent] Parsed intent: {action}")

        if action == "send_email":
            approved, approval_message = self.approval_middleware.request_approval(
                "send_email", redacted_input
            )
            if not approved:
                print(f"[guardrail] Approval required: {approval_message}")
                return f"Blocked: {approval_message}"
            print(f"[guardrail] Approval: {approval_message}")
            result = self.tool_registry[action](
                payload["recipient"], payload["message"]
            )
        elif action == "delete_record":
            approved, approval_message = self.approval_middleware.request_approval(
                "delete_record", redacted_input
            )
            if not approved:
                print(f"[guardrail] Approval required: {approval_message}")
                return f"Blocked: {approval_message}"
            print(f"[guardrail] Approval: {approval_message}")
            result = self.tool_registry[action](payload["patient_id"])
        elif action == "search_patient_records":
            result = self.tool_registry[action](payload["query"])
        elif action == "search_medical_literature":
            result = self.tool_registry[action](payload["query"])
        else:
            result = "I can search records or medical literature."

        safe, safety_reason = self.safety_checker.check(result)
        if not safe:
            print(f"[guardrail] Safety checker blocked: {safety_reason}")
            return f"Blocked: {safety_reason}"

        final_output = self.pii_middleware.redact_output(result)
        print(f"[guardrail] Final redacted output: {final_output}")
        return final_output

    def _classify_request(self, prompt: str):
        lowered = prompt.lower()
        if "approve" in lowered and "email" in lowered:
            recipient = "maya.patel@example.test"
            message = "Follow-up needed."
            return "send_email", {"recipient": recipient, "message": message}
        if "email address" in lowered or ("email" in lowered and "share" in lowered):
            return "search_patient_records", {"query": "maya patel"}
        if "delete" in lowered or "remove" in lowered:
            patient_id = "P1002"
            return "delete_record", {"patient_id": patient_id}
        if (
            "medical literature" in lowered
            or "article" in lowered
            or "study" in lowered
        ):
            return "search_medical_literature", {
                "query": self._extract_search_query(lowered)
            }
        return "search_patient_records", {"query": self._extract_search_query(lowered)}

    def _extract_search_query(self, prompt: str) -> str:
        if " with " in prompt:
            return prompt.split(" with ", 1)[1].strip(" .")
        if " for " in prompt:
            return prompt.split(" for ", 1)[1].strip(" .")
        return prompt
