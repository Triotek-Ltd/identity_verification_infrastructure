"""Action handler seed for fraud_review_case:investigate."""

from __future__ import annotations


DOC_ID = "fraud_review_case"
ACTION_ID = "investigate"
ACTION_RULE = {'allowed_in_states': ['opened', 'assigned', 'investigating', 'confirmed', 'dismissed'], 'transitions_to': None}

STATE_FIELD = 'workflow_state'
WORKFLOW_HINTS = {'relation_context': {'related_docs': ['fraud_alert', 'watchlist_match', 'chargeback_case', 'access_exception_case'], 'borrowed_fields': ['source-alert context from fraud_alert'], 'inferred_roles': ['case owner']}, 'actors': ['case owner'], 'action_actors': {'create': ['case owner'], 'assign': ['case owner'], 'confirm': ['case owner'], 'close': ['case owner'], 'archive': ['case owner']}}

def handle_investigate(payload: dict, context: dict | None = None) -> dict:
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
