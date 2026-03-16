"""Action handler seed for document_verification_result:normalize."""

from __future__ import annotations


DOC_ID = "document_verification_result"
ACTION_ID = "normalize"
ACTION_RULE = {'allowed_in_states': ['received', 'normalized', 'linked'], 'transitions_to': None}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['document_check_case', 'document_exception_case', 'verified_identity_profile'], 'borrowed_fields': ['case context from document_check_case'], 'inferred_roles': ['case owner']}, 'actors': ['case owner'], 'action_actors': {'record': ['case owner'], 'archive': ['case owner']}}

def handle_normalize(payload: dict, context: dict | None = None) -> dict:
    context = context or {}
    next_state = ACTION_RULE.get("transitions_to")
    updates = {STATE_FIELD: next_state} if STATE_FIELD and next_state else {}
    return {
        "doc_id": DOC_ID,
        "action_id": ACTION_ID,
        "payload": payload,
        "context": context,
        "allowed_in_states": ACTION_RULE.get("allowed_in_states", []),
        "next_state": next_state,
        "updates": updates,
        "workflow_objective": WORKFLOW_HINTS.get("business_objective"),
    }
