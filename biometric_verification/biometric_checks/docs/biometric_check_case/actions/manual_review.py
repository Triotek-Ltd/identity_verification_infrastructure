"""Action handler seed for biometric_check_case:manual_review."""

from __future__ import annotations


DOC_ID = "biometric_check_case"
ACTION_ID = "manual_review"
ACTION_RULE = {'allowed_in_states': ['initiated', 'processing', 'passed', 'failed', 'manual_review'], 'transitions_to': None}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['biometric_match_result', 'biometric_event_log', 'fraud_alert'], 'borrowed_fields': ['subject/provider context from linked source/setup docs'], 'inferred_roles': ['case owner']}, 'actors': ['case owner'], 'action_actors': {'create': ['case owner'], 'submit': ['case owner'], 'review': ['case owner'], 'close': ['case owner'], 'archive': ['case owner']}}

def handle_manual_review(payload: dict, context: dict | None = None) -> dict:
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
