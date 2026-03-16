"""Action handler seed for watchlist_match:escalate."""

from __future__ import annotations


DOC_ID = "watchlist_match"
ACTION_ID = "escalate"
ACTION_RULE = {'allowed_in_states': ['detected', 'reviewed', 'cleared', 'escalated'], 'transitions_to': 'escalated'}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['fraud_alert', 'fraud_review_case', 'verified_identity_profile'], 'borrowed_fields': ['subject/profile context from linked records'], 'inferred_roles': ['case owner']}, 'actors': ['case owner'], 'action_actors': {'create': ['case owner'], 'review': ['case owner'], 'archive': ['case owner']}}

def handle_escalate(payload: dict, context: dict | None = None) -> dict:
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
